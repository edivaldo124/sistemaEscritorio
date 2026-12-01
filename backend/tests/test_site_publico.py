"""
Testes do site público da MFV Advocacia (Início, Áreas de atuação, O escritório, Contato).

Verificam o que a atividade pede de um site multipágina: páginas distintas, navegação que funciona,
conteúdo coerente com o briefing e nenhuma informação inventada ou quebrada.
"""

from __future__ import annotations

import os
import re
import tempfile
import unittest
from html.parser import HTMLParser
from typing import List, Set
from unittest import mock
from urllib.parse import urlparse

from backend.config import get_database_url
from backend.database import get_engine
from backend.tests.apoio import AMBIENTE_SISTEMA_INTERNO, ambiente_limpo, criar_app
from servicos.conteudo_publico import MANCHETES_INICIO

PAGINAS_PUBLICAS = ["/", "/inicio", "/areas-de-atuacao", "/escritorio", "/artigos", "/contato", "/termos", "/privacidade"]
PAGINAS_DE_CONTEUDO = ["/", "/areas-de-atuacao", "/escritorio", "/artigos", "/contato"]


class _ColetorDeLinks(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.destinos: Set[str] = set()

    def handle_starttag(self, tag: str, attrs: List[tuple]) -> None:
        for nome, valor in attrs:
            if nome in ("href", "src", "srcset") and valor:
                for parte in valor.split(","):
                    candidato = parte.strip().split(" ")[0]
                    if candidato.startswith("/") and not candidato.startswith("//"):
                        self.destinos.add(urlparse(candidato).path)


class SitePublicoTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.db_fd, self.db_path = tempfile.mkstemp(suffix=".db")
        self.app = criar_app(self.db_path)
        self.client = self.app.test_client()

    def tearDown(self) -> None:
        get_engine().dispose()
        os.close(self.db_fd)
        if os.path.exists(self.db_path):
            os.unlink(self.db_path)

    def _html(self, rota: str) -> str:
        resp = self.client.get(rota)
        self.assertEqual(resp.status_code, 200, rota)
        return resp.get_data(as_text=True)

    def test_paginas_publicas_respondem_e_compartilham_a_navegacao(self) -> None:
        for rota in PAGINAS_PUBLICAS:
            with self.subTest(rota=rota):
                html = self._html(rota)
                for destino in ("/areas-de-atuacao", "/escritorio", "/artigos", "/contato"):
                    self.assertIn(f'href="{destino}"', html)
                self.assertIn("<footer", html)

    def test_sem_sistema_interno_serve_so_o_site_e_bloqueia_o_resto(self) -> None:
        cliente = self.client  # padrão: SISTEMA_INTERNO não definida
        for rota in PAGINAS_PUBLICAS:
            with self.subTest(rota=rota):
                self.assertEqual(cliente.get(rota).status_code, 200)
        self.assertEqual(cliente.get("/static/css/tokens.css").status_code, 200)
        for rota in ("/api/health", "/api/clientes", "/api/usuarios", "/login", "/painel", "/clientes", "/processos"):
            with self.subTest(rota=rota):
                self.assertEqual(cliente.get(rota).status_code, 404)
        resposta = cliente.get("/api/clientes", headers={"X-MFV-Role": "SOCIO"})
        self.assertEqual(resposta.status_code, 404)
        self.assertEqual(cliente.post("/api/auth/login", json={"email": "barbara@mfv.adv.br", "senha": "19571"}).status_code, 404)

    def test_na_vercel_sem_variaveis_o_sistema_interno_fica_fechado(self) -> None:
        ambiente = ambiente_limpo(VERCEL="1")
        for nome in ("PYTHON_DATABASE_URL", "DATABASE_URL"):
            ambiente.pop(nome, None)
        with mock.patch.dict(os.environ, ambiente, clear=True):
            self.assertEqual(get_database_url(), "sqlite:////tmp/mfv.db")
        cliente = criar_app(self.db_path, VERCEL="1").test_client()
        self.assertEqual(cliente.get("/").status_code, 200)
        for rota in ("/api/clientes", "/login", "/painel"):
            with self.subTest(rota=rota):
                self.assertEqual(cliente.get(rota).status_code, 404)

    def test_quatro_paginas_de_conteudo_sao_distintas(self) -> None:
        titulos = set()
        for rota in PAGINAS_DE_CONTEUDO:
            match = re.search(r"<title>(.*?)</title>", self._html(rota), re.S)
            self.assertIsNotNone(match, rota)
            titulos.add(match.group(1).strip())
        self.assertEqual(len(titulos), len(PAGINAS_DE_CONTEUDO))

    def test_todos_os_links_e_arquivos_internos_existem(self) -> None:
        for rota in PAGINAS_PUBLICAS:
            coletor = _ColetorDeLinks()
            coletor.feed(self._html(rota))
            for destino in sorted(coletor.destinos):
                with self.subTest(pagina=rota, destino=destino):
                    self.assertLess(self.client.get(destino).status_code, 400)

    def test_fatos_conferidos_aparecem_e_os_errados_nao(self) -> None:
        contato = self._html("/contato")
        for esperado in ("07h30", "13h30", "@mfvadvogados", "contato@mfv.adv.br", "58800-510", "98122-9292"):
            self.assertIn(esperado, contato)
        for errado in ("08h00", "14h00", "@mfvadvocacia", "8804-0135"):
            for rota in PAGINAS_PUBLICAS:
                self.assertNotIn(errado, self._html(rota), f"{errado!r} em {rota}")

    def test_socios_com_oab_conferida(self) -> None:
        html = self._html("/escritorio")
        self.assertIn("OAB/PB 19.571", html)
        self.assertIn("OAB/PB 19.503", html)

    def test_sem_marcas_de_template_quebrado(self) -> None:
        for rota in PAGINAS_PUBLICAS:
            html = self._html(rota)
            with self.subTest(rota=rota):
                self.assertNotIn("{{", html)
                self.assertNotIn("{%", html)
                self.assertNotRegex(html, r">\s*None\s*<")
                self.assertNotIn("undefined", html.lower())

    def test_conteudo_sem_promessa_de_resultado_nem_depoimento(self) -> None:
        proibidas = ("garantimos", "garantia de resultado", "melhor escritório", "100%", "depoimentos de clientes")
        for rota in PAGINAS_DE_CONTEUDO:
            texto = self._html(rota).lower()
            for termo in proibidas:
                self.assertNotIn(termo, texto, f"{termo!r} em {rota}")

    def test_login_nao_traz_credenciais_preenchidas(self) -> None:
        self.client = criar_app(self.db_path, **AMBIENTE_SISTEMA_INTERNO).test_client()
        html = self._html("/login")
        self.assertNotIn("19.571", html)
        self.assertNotIn("barbara@mfv.adv.br", html)
        self.assertIn('type="password"', html)

    def test_artigos_trazem_os_quatro_textos_do_blog_oficial(self) -> None:
        html = self._html("/artigos")
        for titulo in (
            "Compliance empresarial: por onde começar",
            "Agenda de eventos 2026: atualização e mercado",
            "Contratos essenciais para empresas: o básico bem feito",
            "MFV celebra 10 anos de atuacao",
        ):
            self.assertIn(titulo, html)
        self.assertEqual(html.count("https://mfv.adv.br/blog/"), 4)

    def test_pagina_de_erro_usa_o_layout_publico(self) -> None:
        resp = self.client.get("/essa-pagina-nao-existe")
        self.assertEqual(resp.status_code, 404)
        html = resp.get_data(as_text=True)
        self.assertIn("Página não encontrada", html)
        self.assertIn('href="/contato"', html)


    def test_home_tem_trilho_cinematografico_com_um_so_h1(self) -> None:
        html = self._html("/")
        self.assertEqual(html.count("<h1"), 1, "a Home deve ter um único h1: o nome do escritório")
        self.assertIn("data-trilho", html)
        self.assertIn('data-ato="1"', html)
        self.assertIn('data-ato="2" inert', html, "o ato das manchetes nasce inerte: só o ato visível recebe foco")
        self.assertEqual(html.count('class="manchete '), len(MANCHETES_INICIO))
        for manchete in MANCHETES_INICIO:
            for linha in manchete["linhas"]:
                self.assertIn(linha, html)
        self.assertEqual(html.count("data-abertura"), 1)
        self.assertIn('data-medidor-valor>00<', html)

    def test_paginas_publicas_sem_script_nem_estilo_inline(self) -> None:
        for rota in PAGINAS_PUBLICAS:
            html = self._html(rota)
            with self.subTest(rota=rota):
                self.assertNotRegex(html, r"<script(?![^>]*\bsrc=)[^>]*>", "todo script deve vir de static/js")
                self.assertNotIn(" style=", html, "nenhum atributo style: a profundidade é escrita por variáveis CSS")
                self.assertNotIn("<style", html)


if __name__ == "__main__":
    unittest.main()
