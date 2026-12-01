"""Testes do bot que mantém o site acordado no Render (servicos/keep_alive.py)."""

from __future__ import annotations

import os
import threading
import unittest
import urllib.error
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from unittest import mock

from servicos import keep_alive

BRASILIA = keep_alive.FUSO_BRASILIA


class _Servidor(BaseHTTPRequestHandler):
    status = 200

    def do_GET(self) -> None:  # noqa: N802 (nome exigido pelo http.server)
        self.send_response(self.status)
        if self.status == 302:
            self.send_header("Location", "https://outro-site.example/")
        self.end_headers()

    def log_message(self, *args) -> None:  # silencia o log do http.server
        pass


class ConfiguracaoTest(unittest.TestCase):
    def test_intervalo_fica_entre_o_piso_e_o_teto(self) -> None:
        casos = {"": 600, "5": 60, "300": 300, "9999": 840, "dez": 600}
        for bruto, esperado in casos.items():
            with self.subTest(bruto=bruto), mock.patch.dict(os.environ, {"KEEP_ALIVE_INTERVALO": bruto}):
                self.assertEqual(keep_alive._intervalo(), esperado)

    def test_horario_padrao_e_invalidos_voltam_para_7_23(self) -> None:
        casos = {"": (7, 23), "0-24": (0, 24), "8-18": (8, 18), "23-7": (7, 23), "7": (7, 23), "a-b": (7, 23), "0-25": (7, 23)}
        for bruto, esperado in casos.items():
            with self.subTest(bruto=bruto), mock.patch.dict(os.environ, {"KEEP_ALIVE_HORARIO": bruto}):
                self.assertEqual(keep_alive._horario(), esperado)

    def test_faixa_inclui_o_inicio_e_exclui_o_fim_no_horario_de_brasilia(self) -> None:
        for hora, esperado in {6: False, 7: True, 22: True, 23: False}.items():
            with self.subTest(hora=hora):
                agora = datetime(2026, 12, 1, hora, 30, tzinfo=BRASILIA)
                self.assertEqual(keep_alive._dentro_do_horario((7, 23), agora), esperado)
        # 10h UTC são 7h em Brasília.
        utc = datetime.fromisoformat("2026-12-01T10:05:00+00:00")
        self.assertTrue(keep_alive._dentro_do_horario((7, 23), utc))


class IniciarTest(unittest.TestCase):
    def tearDown(self) -> None:
        keep_alive.parar()

    def test_desligado_sem_keep_alive(self) -> None:
        with mock.patch.dict(os.environ, {"RENDER_EXTERNAL_URL": "https://mfv.example"}, clear=True):
            self.assertFalse(keep_alive.iniciar())

    def test_desligado_sem_endereco_https_do_render(self) -> None:
        for base in ("", "http://mfv.example"):
            ambiente = {"KEEP_ALIVE": "true", "RENDER_EXTERNAL_URL": base}
            with self.subTest(base=base), mock.patch.dict(os.environ, ambiente, clear=True):
                self.assertFalse(keep_alive.iniciar())

    def test_sobe_uma_thread_so_e_pinga_a_pagina_inicial(self) -> None:
        ambiente = {"KEEP_ALIVE": "true", "RENDER_EXTERNAL_URL": "https://mfv.example/"}
        with mock.patch.dict(os.environ, ambiente, clear=True), mock.patch.object(keep_alive, "_laco") as laco:
            laco.side_effect = lambda *args: keep_alive._parar.wait()
            self.assertTrue(keep_alive.iniciar())
            self.assertFalse(keep_alive.iniciar())
            keep_alive.parar()
        laco.assert_called_once_with("https://mfv.example/", 600, (7, 23))


class PingarTest(unittest.TestCase):
    def _servir(self, status: int) -> str:
        handler = type("Handler", (_Servidor,), {"status": status})
        servidor = HTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=servidor.serve_forever, daemon=True).start()
        self.addCleanup(servidor.server_close)
        self.addCleanup(servidor.shutdown)
        return f"http://127.0.0.1:{servidor.server_port}/"

    def test_200_conta_como_sucesso(self) -> None:
        self.assertTrue(keep_alive._pingar(self._servir(200)))

    def test_erro_e_redirecionamento_contam_como_falha(self) -> None:
        for status in (302, 500):
            with self.subTest(status=status), self.assertLogs("mfv.keep_alive", "WARNING"):
                self.assertFalse(keep_alive._pingar(self._servir(status)))

    def test_falha_de_rede_conta_como_falha(self) -> None:
        erro = urllib.error.URLError("sem rede")
        with mock.patch.object(keep_alive._abridor, "open", side_effect=erro), self.assertLogs("mfv.keep_alive", "WARNING"):
            self.assertFalse(keep_alive._pingar("https://mfv.example/"))


class LacoTest(unittest.TestCase):
    def test_fora_do_horario_nao_pinga(self) -> None:
        esperas = iter([False, True])
        with mock.patch.object(keep_alive._parar, "wait", side_effect=lambda _s: next(esperas)), \
                mock.patch.object(keep_alive, "_dentro_do_horario", return_value=False), \
                mock.patch.object(keep_alive, "_pingar") as pingar:
            keep_alive._laco("https://mfv.example/", 600, (7, 23))
        pingar.assert_not_called()

    def test_falha_encurta_a_espera_seguinte(self) -> None:
        esperas: list = []
        respostas = iter([False, False, True])

        def esperar(segundos: float) -> bool:
            esperas.append(segundos)
            return next(respostas)

        with mock.patch.object(keep_alive._parar, "wait", side_effect=esperar), \
                mock.patch.object(keep_alive, "_dentro_do_horario", return_value=True), \
                mock.patch.object(keep_alive, "_pingar", side_effect=[False, True]):
            keep_alive._laco("https://mfv.example/", 600, (7, 23))
        self.assertEqual(esperas, [600, keep_alive.INTERVALO_RETENTATIVA, 600])


if __name__ == "__main__":
    unittest.main()
