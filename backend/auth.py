"""
Autenticação e controle de acesso por papéis (RBAC) da MFV Advocacia (Sousa - PB).

- Cada usuário tem a própria senha, guardada com hash (scrypt do Werkzeug). Não há PIN compartilhado.
- A sessão é um cookie HttpOnly + SameSite=Lax assinado (itsdangerous) que guarda só o id do usuário
  e a versão da sessão. A cada requisição o usuário é relido do banco: conta desativada, papel alterado
  e sessão encerrada (logout, troca de senha) valem na hora.
- Sem sessão válida não há usuário: as rotas protegidas respondem 401.
"""

from __future__ import annotations

import logging
import re
import secrets
import threading
import time
from dataclasses import dataclass
from functools import lru_cache, wraps
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from flask import Request, Response, current_app, g, jsonify, request
from itsdangerous import BadSignature, URLSafeTimedSerializer
from sqlalchemy import select
from sqlalchemy.orm import Session, lazyload
from werkzeug.security import check_password_hash, generate_password_hash

from backend.database import ensure_institutional_users, session_scope
from backend.models import User

COOKIE_NAME = "mfv_py_session"
TOKEN_MAX_AGE_SECONDS = 60 * 60 * 12  # 12 horas
SENHA_MINIMA = 8
SENHA_MAXIMA = 128
ERRO_DE_LOGIN = "E-mail ou senha incorretos."

# Identificadores públicos do escritório (sigla, números de OAB, CNPJ) não servem como senha.
TERMOS_PROIBIDOS_NA_SENHA = ("mfv", "19571", "19503", "22233391")

# Tentativas erradas de login numa janela de 15 minutos (ASVS 6.3.1).
JANELA_DE_TENTATIVAS = 15 * 60
LIMITE_POR_IP_E_EMAIL = 5
LIMITE_POR_EMAIL = 20

auditoria = logging.getLogger("mfv.auditoria")
if not auditoria.handlers:
    # Vai para a saída de erro do processo (logs da Vercel/Render); e-mails e caminhos entram com %r,
    # o que escapa quebras de linha (sem injeção de linhas falsas no log).
    _saida_auditoria = logging.StreamHandler()
    _saida_auditoria.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))
    auditoria.addHandler(_saida_auditoria)
    auditoria.setLevel(logging.INFO)
    auditoria.propagate = False

_ARQUIVO_SENHAS_COMUNS = Path(__file__).with_name("senhas_comuns.txt")
_NAO_RESOLVIDO = object()


@lru_cache(maxsize=1)
def _senhas_comuns() -> frozenset:
    with _ARQUIVO_SENHAS_COMUNS.open(encoding="utf-8") as arquivo:
        return frozenset(
            linha.strip() for linha in arquivo if linha.strip() and not linha.startswith("#")
        )


@lru_cache(maxsize=1)
def _hash_ficticio() -> str:
    # Conferido quando a conta não existe ou não tem senha, para a resposta levar o mesmo tempo.
    return generate_password_hash(secrets.token_urlsafe(16))


def validar_politica_de_senha(senha: str, email: str = "") -> Optional[str]:
    """Regras do ASVS 5.0 nível 1 (6.2.1 e 6.2.4): devolve a mensagem de erro, ou None se a senha serve."""
    if len(senha) < SENHA_MINIMA:
        return f"A senha precisa ter pelo menos {SENHA_MINIMA} caracteres."
    if len(senha) > SENHA_MAXIMA:
        return f"A senha pode ter no máximo {SENHA_MAXIMA} caracteres."
    minuscula = senha.lower()
    if minuscula in _senhas_comuns():
        return "Essa senha está entre as mais usadas. Escolha outra."
    so_letras_e_numeros = re.sub(r"[^a-z0-9]", "", minuscula)
    proibidos = list(TERMOS_PROIBIDOS_NA_SENHA)
    parte_local = email.strip().lower().split("@")[0]
    if len(parte_local) >= 3:
        proibidos.append(parte_local)
    if any(termo in minuscula or termo in so_letras_e_numeros for termo in proibidos):
        return "A senha não pode conter o e-mail, a sigla, o CNPJ nem os números de OAB do escritório."
    return None


# =========================================================================
# Token de sessão
# =========================================================================
def _serializador() -> URLSafeTimedSerializer:
    return URLSafeTimedSerializer(current_app.secret_key, salt="mfv-advocacia-sessao-v2")


def create_session_token(user_id: str, versao: int) -> str:
    return _serializador().dumps({"sub": user_id, "ver": versao})


def verify_session_token(token: str) -> Optional[Dict[str, Any]]:
    try:
        dados = _serializador().loads(token, max_age=TOKEN_MAX_AGE_SECONDS)
    except BadSignature:  # inclui SignatureExpired
        return None
    if isinstance(dados, dict) and isinstance(dados.get("sub"), str) and isinstance(dados.get("ver"), int):
        return dados
    return None


def _buscar_usuario_por_email(sessao: Session, email: str) -> Optional[User]:
    return sessao.scalar(select(User).where(User.email == email).options(lazyload("*")))


def resolve_current_user(req: Request) -> Optional[Dict[str, Any]]:
    """Usuário da sessão, relido do banco; None se não houver sessão válida.

    Só o cookie HttpOnly vale: não há cabeçalho Bearer, X-MFV-* nem usuário padrão.
    """
    em_cache = g.get("_usuario_da_sessao", _NAO_RESOLVIDO)
    if em_cache is not _NAO_RESOLVIDO:
        return em_cache

    usuario: Optional[Dict[str, Any]] = None
    token = req.cookies.get(COOKIE_NAME)
    dados = verify_session_token(token) if token else None
    if dados:
        with session_scope() as sessao:
            user = sessao.get(User, dados["sub"], options=[lazyload("*")])
            if (
                user is not None
                and user.ativo
                and user.senhaHash
                and user.sessaoVersao == dados["ver"]
            ):
                usuario = user.to_dict()
    g._usuario_da_sessao = usuario
    return usuario


def require_role(*allowed_roles: str) -> Callable[..., Any]:
    normalized = {r.upper() for r in allowed_roles}

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(fn)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            user = resolve_current_user(request)
            if user is None:
                return jsonify({"error": "Faça login para continuar."}), 401
            g.current_user = user
            user_role = str(user.get("role", "")).upper()
            if normalized and user_role not in normalized:
                return (
                    jsonify(
                        {
                            "error": (
                                f"Acesso negado (RBAC). Perfil '{user_role}' não possui "
                                f"permissão para esta operação. Perfis autorizados: {sorted(normalized)}."
                            )
                        }
                    ),
                    403,
                )
            return fn(*args, **kwargs)

        return wrapper

    return decorator


# =========================================================================
# Login, logout e cadastro de senha
# =========================================================================
class LimiteDeTentativas:
    """Conta logins errados por IP + e-mail e por e-mail, em memória (um por aplicação)."""

    def __init__(self) -> None:
        self._falhas: Dict[str, List[float]] = {}
        self._trava = threading.Lock()

    @staticmethod
    def _chaves(ip: str, email: str) -> List[Tuple[str, int]]:
        return [(f"ip:{ip}|{email}", LIMITE_POR_IP_E_EMAIL), (f"email:{email}", LIMITE_POR_EMAIL)]

    def _recentes(self, chave: str, agora: float) -> List[float]:
        lista = [t for t in self._falhas.get(chave, ()) if agora - t < JANELA_DE_TENTATIVAS]
        if lista:
            self._falhas[chave] = lista
        else:
            self._falhas.pop(chave, None)
        return lista

    def bloqueado(self, ip: str, email: str) -> bool:
        agora = time.monotonic()
        with self._trava:
            return any(len(self._recentes(chave, agora)) >= limite for chave, limite in self._chaves(ip, email))

    def registrar_falha(self, ip: str, email: str) -> None:
        agora = time.monotonic()
        with self._trava:
            if len(self._falhas) > 10_000:
                for chave in list(self._falhas):
                    self._recentes(chave, agora)
            for chave, _ in self._chaves(ip, email):
                self._falhas.setdefault(chave, []).append(agora)

    def limpar(self, ip: str, email: str) -> None:
        with self._trava:
            for chave, _ in self._chaves(ip, email):
                self._falhas.pop(chave, None)


def _limite_de_tentativas() -> LimiteDeTentativas:
    return current_app.extensions.setdefault("mfv_limite_de_login", LimiteDeTentativas())


def ip_do_cliente(req: Request) -> str:
    return req.remote_addr or "desconhecido"


@dataclass
class ResultadoLogin:
    usuario: Optional[Dict[str, Any]] = None
    token: Optional[str] = None
    erro: Optional[str] = None
    status: int = 200


def authenticate_credentials(email: str, senha: str, ip: str) -> ResultadoLogin:
    # 160 = limite do LoginRequest; o formulário HTML não tem limite e o e-mail vira chave do contador.
    email_limpo = email.strip().lower()[:160]
    limite = _limite_de_tentativas()
    if limite.bloqueado(ip, email_limpo):
        auditoria.warning("login_bloqueado email=%r ip=%s", email_limpo, ip)
        return ResultadoLogin(erro="Muitas tentativas erradas. Espere 15 minutos e tente de novo.", status=429)

    with session_scope() as sessao:
        ensure_institutional_users(sessao)
        user = _buscar_usuario_por_email(sessao, email_limpo)
        hash_salvo = user.senhaHash if user is not None and user.ativo and user.senhaHash else None
        senha_valida = len(senha) <= SENHA_MAXIMA and check_password_hash(hash_salvo or _hash_ficticio(), senha)
        if user is None or hash_salvo is None or not senha_valida:
            limite.registrar_falha(ip, email_limpo)
            auditoria.warning("login_falhou email=%r ip=%s", email_limpo, ip)
            return ResultadoLogin(erro=ERRO_DE_LOGIN, status=401)
        limite.limpar(ip, email_limpo)
        auditoria.info("login email=%r ip=%s", email_limpo, ip)
        return ResultadoLogin(usuario=user.to_dict(), token=create_session_token(user.id, user.sessaoVersao))


def encerrar_sessao(req: Request) -> None:
    """Invalida no servidor todas as sessões abertas do usuário: apagar o cookie não basta (ASVS 7.4.1)."""
    usuario = resolve_current_user(req)
    if usuario is None:
        return
    with session_scope() as sessao:
        user = sessao.get(User, usuario["id"], options=[lazyload("*")])
        if user is not None:
            user.sessaoVersao = (user.sessaoVersao or 0) + 1
    g._usuario_da_sessao = None
    auditoria.info("logout email=%r", usuario["email"])


def definir_senha(email: str, senha: str) -> Optional[str]:
    """Grava o hash da nova senha e encerra as sessões abertas. Devolve a mensagem de erro, ou None."""
    email_limpo = email.strip().lower()
    erro = validar_politica_de_senha(senha, email_limpo)
    if erro:
        return erro
    with session_scope() as sessao:
        ensure_institutional_users(sessao)
        user = _buscar_usuario_por_email(sessao, email_limpo)
        if user is None:
            return "Nenhum usuário cadastrado com esse e-mail."
        user.senhaHash = generate_password_hash(senha)
        user.sessaoVersao = (user.sessaoVersao or 0) + 1
    auditoria.info("senha_definida email=%r", email_limpo)
    return None


def attach_session_cookie(response: Response, token: str) -> Response:
    response.set_cookie(
        COOKIE_NAME,
        token,
        max_age=TOKEN_MAX_AGE_SECONDS,
        httponly=True,
        samesite="Lax",
        secure=bool(current_app.config.get("SESSION_COOKIE_SECURE")),
        path="/",
    )
    return response


def clear_session_cookie(response: Response) -> Response:
    response.delete_cookie(
        COOKIE_NAME,
        path="/",
        samesite="Lax",
        httponly=True,
        secure=bool(current_app.config.get("SESSION_COOKIE_SECURE")),
    )
    return response
