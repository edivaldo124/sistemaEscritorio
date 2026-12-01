"""Bot que mantém o site acordado no plano gratuito do Render.

O Render derruba o serviço gratuito depois de ~15 minutos sem requisições de entrada, e o
visitante seguinte espera quase um minuto. Com KEEP_ALIVE=true, uma thread daemon faz um GET na
página inicial, pelo endereço público do serviço, a cada KEEP_ALIVE_INTERVALO segundos (padrão
600, aceito entre 60 e 840). A requisição volta pelo proxy do Render e conta como tráfego.

- Só pinga dentro de KEEP_ALIVE_HORARIO, no horário de Brasília (padrão "7-23": das 7h às 22h59).
  Fora da faixa o serviço hiberna e não gasta horas. "0-24" pinga o dia inteiro.
- As 750 horas grátis do Render são do workspace inteiro, divididas entre todos os serviços:
  24 h por dia gastariam ~744 horas só neste. Das 7h às 23h fica em ~500.
- O bot não acorda um serviço já hibernado: quem acorda o site às 7h é o
  .github/workflows/acordar-site.yml.
- O destino vem de RENDER_EXTERNAL_URL, que o próprio Render define; nunca da requisição.
  Fora do Render (sem a variável) o bot não sobe.
- Cada worker do Gunicorn tem a própria thread: com --workers 2 saem dois pings por intervalo.
"""

from __future__ import annotations

import logging
import os
import threading
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from typing import Optional, Tuple

logger = logging.getLogger("mfv.keep_alive")

CAMINHO_PING = "/"
INTERVALO_PADRAO = 600
# O piso evita que um erro de digitação vire um laço de requisições; o teto fica abaixo dos
# ~15 minutos que o Render espera para hibernar.
INTERVALO_MINIMO = 60
INTERVALO_MAXIMO = 840
INTERVALO_RETENTATIVA = 60
TIMEOUT = 15
HORARIO_PADRAO = (7, 23)
FUSO_BRASILIA = timezone(timedelta(hours=-3))  # sem horário de verão desde 2019

_parar = threading.Event()
_trava = threading.Lock()
_thread: Optional[threading.Thread] = None


class _SemRedirecionamento(urllib.request.HTTPRedirectHandler):
    """Um 3xx inesperado vira falha em vez de levar o ping para outro endereço."""

    def redirect_request(self, *args, **kwargs):  # type: ignore[no-untyped-def]
        return None


_abridor = urllib.request.build_opener(_SemRedirecionamento)


def _ligado() -> bool:
    return os.environ.get("KEEP_ALIVE", "").strip().lower() in {"1", "true", "yes", "on"}


def _intervalo() -> int:
    bruto = os.environ.get("KEEP_ALIVE_INTERVALO", "").strip()
    if not bruto:
        return INTERVALO_PADRAO
    try:
        segundos = int(bruto)
    except ValueError:
        logger.warning("KEEP_ALIVE_INTERVALO inválido (%r); usando %s s.", bruto, INTERVALO_PADRAO)
        return INTERVALO_PADRAO
    return max(INTERVALO_MINIMO, min(segundos, INTERVALO_MAXIMO))


def _horario() -> Tuple[int, int]:
    bruto = os.environ.get("KEEP_ALIVE_HORARIO", "").strip()
    if not bruto:
        return HORARIO_PADRAO
    try:
        inicio, fim = (int(parte) for parte in bruto.split("-"))
    except ValueError:
        inicio, fim = -1, -1
    if not 0 <= inicio < fim <= 24:
        logger.warning("KEEP_ALIVE_HORARIO inválido (%r); usando %s-%s.", bruto, *HORARIO_PADRAO)
        return HORARIO_PADRAO
    return inicio, fim


def _dentro_do_horario(horario: Tuple[int, int], agora: Optional[datetime] = None) -> bool:
    hora = (agora or datetime.now(FUSO_BRASILIA)).astimezone(FUSO_BRASILIA).hour
    return horario[0] <= hora < horario[1]


def _pingar(url: str) -> bool:
    requisicao = urllib.request.Request(url, headers={"User-Agent": "mfv-keepalive/1.0"})
    try:
        with _abridor.open(requisicao, timeout=TIMEOUT) as resposta:
            status = resposta.status
    except urllib.error.HTTPError as exc:
        status = exc.code
    except (urllib.error.URLError, OSError) as exc:
        logger.warning("Keep-alive falhou: %s", exc)
        return False
    if status != 200:
        logger.warning("Keep-alive recebeu HTTP %s de %s.", status, url)
        return False
    return True


def _laco(url: str, intervalo: int, horario: Tuple[int, int]) -> None:
    # Espera antes do primeiro ping: o processo acabou de subir, então já está acordado.
    espera = intervalo
    while not _parar.wait(espera):
        if not _dentro_do_horario(horario):
            espera = intervalo
            continue
        # Uma falha passageira não deve deixar dois intervalos inteiros sem ping.
        espera = intervalo if _pingar(url) else INTERVALO_RETENTATIVA


def iniciar() -> bool:
    """Sobe a thread quando KEEP_ALIVE=true e o Render informa o endereço público."""
    global _thread
    if not _ligado():
        return False
    base = os.environ.get("RENDER_EXTERNAL_URL", "").strip().rstrip("/")
    if not base.startswith("https://"):
        logger.warning("Keep-alive desligado: RENDER_EXTERNAL_URL ausente ou sem https (%r).", base)
        return False
    url = base + CAMINHO_PING
    intervalo, horario = _intervalo(), _horario()
    with _trava:
        if _thread is not None and _thread.is_alive():
            return False
        _thread = threading.Thread(
            target=_laco, args=(url, intervalo, horario), name="keep-alive", daemon=True
        )
        _thread.start()
    # Em warning porque o app não configura logging: só warning para cima chega ao log do Render.
    logger.warning(
        "Keep-alive ativo: %s a cada %s s, das %sh às %sh (Brasília).", url, intervalo, *horario
    )
    return True


def parar() -> None:
    """Encerra o laço. Usado pelos testes; em produção a thread é daemon."""
    global _thread
    _parar.set()
    with _trava:
        thread, _thread = _thread, None
    if thread is not None:
        thread.join(timeout=5)
    _parar.clear()
