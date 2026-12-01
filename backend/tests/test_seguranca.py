"""
Testes de regressão dos achados do relatório de segurança de 30/11/2026.
Cada teste falhava no código anterior às correções; o número do achado está no nome.
"""

from __future__ import annotations

import os
import tempfile
import unittest

from itsdangerous import URLSafeTimedSerializer

from backend.auth import COOKIE_NAME, LIMITE_POR_IP_E_EMAIL, definir_senha, validar_politica_de_senha
from backend.database import get_engine, session_scope
from backend.models import User
from backend.tests.apoio import (
    AMBIENTE_SISTEMA_INTERNO,
    CHAVE_DE_TESTE,
    SENHA_BARBARA,
    SENHA_HIGOR,
    SENHA_SECRETARIA,
    criar_app,
    criar_app_interno,
    entrar,
)

ROTAS_INTERNAS = ["/painel", "/config", "/chat", "/documentos", "/minha-conta", "/clientes", "/processos", "/agenda", "/equipe"]
API_INTERNA = ["/api/resumo", "/api/clientes", "/api/processos", "/api/agenda", "/api/documentos", "/api/chat", "/api/usuarios", "/api/auth/me"]
CHAVE_PUBLICADA = "mfv-advocacia-sousa-pb-python-secret-key-2026"


class _ComBanco(unittest.TestCase):
    def setUp(self) -> None:
        self.db_fd, self.db_path = tempfile.mkstemp(suffix=".db")

    def tearDown(self) -> None:
        get_engine().dispose()
        os.close(self.db_fd)
        if os.path.exists(self.db_path):
            os.unlink(self.db_path)


class SistemaInternoTestCase(_ComBanco):
    def setUp(self) -> None:
        super().setUp()
        self.app = criar_app_interno(self.db_path)
        self.client = self.app.test_client()

    def _cookie(self) -> str:
        cookie = self.client.get_cookie(COOKIE_NAME)
        self.assertIsNotNone(cookie)
        return cookie.value

    def _cliente_do_ip(self, ip: str):
        cliente = self.app.test_client()
        cliente.environ_base["REMOTE_ADDR"] = ip
        return cliente

    def _csrf(self) -> str:
        with self.client.session_transaction() as sessao:
            return sessao["csrf_token"]

    # 1 e 2: sem login não há usuário, nem na API nem nas páginas
    def test_01_02_anonimo_nao_entra(self) -> None:
        for rota in API_INTERNA:
            with self.subTest(rota=rota):
                self.assertEqual(self.client.get(rota).status_code, 401)
        criar = self.client.post("/api/usuarios", json={"name": "Invasor", "email": "x@x.test", "role": "SOCIO", "cargo": "c", "especialidade": "e"})
        self.assertEqual(criar.status_code, 401)
        for rota in ROTAS_INTERNAS:
            with self.subTest(rota=rota):
                resp = self.client.get(rota)
                self.assertEqual(resp.status_code, 302)
                self.assertTrue(resp.headers["Location"].endswith("/login"))

    def test_02_rotas_livres_e_404_continuam(self) -> None:
        for rota in ("/", "/contato", "/login", "/recuperar", "/api/health", "/api/institucional", "/static/css/tokens.css"):
            with self.subTest(rota=rota):
                self.assertEqual(self.client.get(rota).status_code, 200)
        self.assertEqual(self.client.get("/essa-pagina-nao-existe").status_code, 404)
        self.assertEqual(self.client.get("/api/nao-existe").status_code, 404)
        self.assertEqual(self.client.options("/api/nao-existe").status_code, 404)

    # 3: cabeçalhos de identidade não valem nada
    def test_03_cabecalhos_x_mfv_ignorados(self) -> None:
        cabecalhos = {"X-MFV-Role": "SOCIO", "X-MFV-User-Email": "qualquer@example.test"}
        self.assertEqual(self.client.get("/api/clientes", headers=cabecalhos).status_code, 401)
        self.assertEqual(self.client.get("/painel", headers=cabecalhos).status_code, 302)

    # 4: os PINs antigos não autenticam ninguém; cada um entra só com a própria senha
    def test_04_pins_antigos_e_senha_de_outro_usuario_nao_entram(self) -> None:
        # Um IP por tentativa, para o limite de tentativas (5 por IP + e-mail) não mascarar o 401.
        for i, pin in enumerate(("19571", "19503", "22233391", "mfv2015", "OAB/PB 19.571", "MFV-SOUSA-PB")):
            with self.subTest(pin=pin):
                self.assertEqual(entrar(self._cliente_do_ip(f"10.0.0.{i}"), "higor@mfv.adv.br", pin).status_code, 401)
        self.assertEqual(entrar(self._cliente_do_ip("10.0.1.1"), "higor@mfv.adv.br", SENHA_BARBARA).status_code, 401)
        self.assertEqual(entrar(self._cliente_do_ip("10.0.1.2"), "higor@mfv.adv.br", SENHA_HIGOR).status_code, 200)

    def test_04_conta_sem_senha_nao_entra(self) -> None:
        with session_scope() as sessao:
            sessao.get(User, "socio-higor-mfv").senhaHash = None
        self.assertEqual(entrar(self.client, "higor@mfv.adv.br", SENHA_HIGOR).status_code, 401)

    def test_04_politica_de_senha(self) -> None:
        self.assertIsNotNone(validar_politica_de_senha("curta1"))
        self.assertIsNotNone(validar_politica_de_senha("password"))
        self.assertIsNotNone(validar_politica_de_senha("12345678"))
        self.assertIsNotNone(validar_politica_de_senha("OAB/PB 19.571 forte"))
        self.assertIsNotNone(validar_politica_de_senha("Minha MFV de todo dia"))
        self.assertIsNotNone(validar_politica_de_senha("barbara do sertao", "barbara@mfv.adv.br"))
        self.assertIsNone(validar_politica_de_senha(SENHA_BARBARA, "barbara@mfv.adv.br"))
        self.assertIsNotNone(definir_senha("barbara@mfv.adv.br", "19571000"))
        self.assertIsNotNone(definir_senha("ninguem@mfv.adv.br", SENHA_BARBARA))

    # 5: token assinado com a chave publicada não vale
    def test_05_token_forjado_com_a_chave_publicada(self) -> None:
        for salt, dados in (
            ("mfv-advocacia-rbac-v1", {"sub": "forjado", "email": "forjado@example.test", "role": "SOCIO"}),
            ("mfv-advocacia-sessao-v2", {"sub": "socio-barbara-mfv", "ver": 1}),
        ):
            forjado = URLSafeTimedSerializer(CHAVE_PUBLICADA, salt=salt).dumps(dados)
            cliente = self.app.test_client()
            cliente.set_cookie(COOKIE_NAME, forjado)
            with self.subTest(salt=salt):
                self.assertEqual(cliente.get("/api/clientes").status_code, 401)

    def test_05_sistema_interno_exige_chave_propria(self) -> None:
        sem_chave = {k: v for k, v in AMBIENTE_SISTEMA_INTERNO.items() if k != "PYTHON_SECRET_KEY"}
        with self.assertRaises(RuntimeError):
            criar_app(self.db_path, **sem_chave)
        with self.assertRaises(RuntimeError):
            criar_app(self.db_path, **{**AMBIENTE_SISTEMA_INTERNO, "PYTHON_SECRET_KEY": CHAVE_PUBLICADA})
        with self.assertRaises(RuntimeError):
            criar_app(self.db_path, **{**AMBIENTE_SISTEMA_INTERNO, "PYTHON_SECRET_KEY": "curta"})

    # 7: logout invalida o token no servidor; o cookie é HttpOnly e Secure na hospedagem
    def test_07_logout_invalida_o_token(self) -> None:
        self.assertEqual(entrar(self.client, "higor@mfv.adv.br", SENHA_HIGOR).status_code, 200)
        copia = self._cookie()
        self.assertEqual(self.client.post("/api/auth/logout").status_code, 200)
        outro = self.app.test_client()
        outro.set_cookie(COOKIE_NAME, copia)
        self.assertEqual(outro.get("/api/clientes").status_code, 401)

    def test_07_troca_de_senha_encerra_sessoes(self) -> None:
        entrar(self.client, "higor@mfv.adv.br", SENHA_HIGOR)
        self.assertEqual(self.client.get("/api/clientes").status_code, 200)
        self.assertIsNone(definir_senha("higor@mfv.adv.br", "Outra senha comprida do socio"))
        self.assertEqual(self.client.get("/api/clientes").status_code, 401)

    def test_07_cookie_secure_na_hospedagem(self) -> None:
        local = entrar(self.client, "higor@mfv.adv.br", SENHA_HIGOR).headers["Set-Cookie"]
        self.assertIn("HttpOnly", local)
        self.assertNotIn("Secure", local)
        ambiente = {k: v for k, v in AMBIENTE_SISTEMA_INTERNO.items() if k != "COOKIE_SECURE"}
        app = criar_app(self.db_path, RENDER="1", **ambiente)
        cookie = entrar(app.test_client(), "higor@mfv.adv.br", SENHA_HIGOR).headers["Set-Cookie"]
        self.assertIn("Secure", cookie)
        self.assertIn("HttpOnly", cookie)

    def test_07_limite_de_tentativas(self) -> None:
        for _ in range(LIMITE_POR_IP_E_EMAIL):
            self.assertEqual(entrar(self.client, "higor@mfv.adv.br", "senha-errada-999").status_code, 401)
        bloqueado = entrar(self.client, "higor@mfv.adv.br", SENHA_HIGOR)
        self.assertEqual(bloqueado.status_code, 429)
        # Outra conta, do mesmo IP, continua podendo entrar.
        self.assertEqual(entrar(self.app.test_client(), "contato@mfv.adv.br", SENHA_SECRETARIA).status_code, 200)

    def test_07_mensagem_de_erro_nao_revela_se_o_email_existe(self) -> None:
        existe = entrar(self.app.test_client(), "higor@mfv.adv.br", "senha-errada-999").get_json()
        nao_existe = entrar(self.app.test_client(), "ninguem@mfv.adv.br", "senha-errada-999").get_json()
        self.assertEqual(existe, nao_existe)

    # 11: papel CLIENTE não lê dados de outros clientes
    def test_11_papel_cliente_sem_acesso_aos_dados(self) -> None:
        entrar(self.client, "barbara@mfv.adv.br", SENHA_BARBARA)
        novo = self.client.post(
            "/api/usuarios",
            json={"name": "Cliente Teste", "email": "cliente@exemplo.test", "role": "CLIENTE", "cargo": "Cliente", "especialidade": "Portal"},
        )
        self.assertEqual(novo.status_code, 201)
        self.assertIsNone(definir_senha("cliente@exemplo.test", "Portal do assistido 2026"))
        cliente = self.app.test_client()
        self.assertEqual(entrar(cliente, "cliente@exemplo.test", "Portal do assistido 2026").status_code, 200)
        for rota in ("/api/resumo", "/api/clientes", "/api/processos", "/api/agenda", "/api/documentos", "/api/usuarios",
                     "/clientes", "/processos", "/documentos", "/painel", "/config", "/chat"):
            with self.subTest(rota=rota):
                self.assertEqual(cliente.get(rota).status_code, 403)
        self.assertEqual(cliente.get("/minha-conta").status_code, 200)

    # 12: conta desativada ou rebaixada perde o acesso na hora
    def test_12_desativar_e_rebaixar_valem_na_hora(self) -> None:
        socia = self.client
        entrar(socia, "barbara@mfv.adv.br", SENHA_BARBARA)
        higor = self.app.test_client()
        entrar(higor, "higor@mfv.adv.br", SENHA_HIGOR)
        self.assertEqual(higor.post("/api/usuarios", json={}).status_code, 400)  # SOCIO passa do RBAC
        self.assertEqual(socia.patch("/api/usuarios", json={"id": "socio-higor-mfv", "role": "ASSISTENTE"}).status_code, 200)
        self.assertEqual(higor.post("/api/usuarios", json={}).status_code, 403)
        self.assertEqual(socia.patch("/api/usuarios", json={"id": "socio-higor-mfv", "ativo": False}).status_code, 200)
        self.assertEqual(higor.get("/api/clientes").status_code, 401)

    # 13: o token não vai no corpo e Bearer não é aceito
    def test_13_token_so_no_cookie(self) -> None:
        resposta = entrar(self.client, "barbara@mfv.adv.br", SENHA_BARBARA)
        self.assertNotIn("token", resposta.get_json())
        token = self._cookie()
        outro = self.app.test_client()
        self.assertEqual(outro.get("/api/clientes", headers={"Authorization": f"Bearer {token}"}).status_code, 401)

    # 14: autor e responsável vêm da sessão
    def test_14_autoria_vem_da_sessao(self) -> None:
        assistente = self.client
        entrar(assistente, "contato@mfv.adv.br", SENHA_SECRETARIA)
        msg = assistente.post(
            "/api/chat",
            json={"conteudo": "Comunicado", "autorId": "socio-barbara-mfv", "autorNome": "Dra. Bárbara", "autorOab": "OAB/PB 19.571"},
        ).get_json()
        self.assertEqual(msg["autorNome"], "Secretaria Jurídica — MFV Advocacia")
        self.assertIsNone(msg["autorOab"])
        doc = assistente.post(
            "/api/documentos",
            json={"titulo": "Declaração", "nomeArquivo": "declaracao.txt", "autorNome": "Dra. Bárbara (OAB/PB 19.571)"},
        ).get_json()
        self.assertEqual(doc["autorNome"], "Secretaria Jurídica — MFV Advocacia")

    # 15: login e logout pelos formulários exigem o token CSRF
    def test_15_formularios_exigem_csrf(self) -> None:
        sem_token = self.client.post("/login", data={"email": "higor@mfv.adv.br", "senha": SENHA_HIGOR})
        self.assertEqual(sem_token.status_code, 400)
        self.assertIn("csrf_token", self.client.get("/login").get_data(as_text=True))
        com_token = self.client.post("/login", data={"email": "higor@mfv.adv.br", "senha": SENHA_HIGOR, "csrf_token": self._csrf()})
        self.assertEqual(com_token.status_code, 302)
        self.assertEqual(self.client.get("/painel").status_code, 200)
        self.assertEqual(self.client.post("/logout", data={}).status_code, 400)
        self.assertEqual(self.client.post("/logout", data={"csrf_token": self._csrf()}).status_code, 302)
        self.assertEqual(self.client.get("/painel").status_code, 302)

    def test_15_login_pelo_formulario_com_senha_errada(self) -> None:
        self.client.get("/login")
        resposta = self.client.post("/login", data={"email": "higor@mfv.adv.br", "senha": "errada-123456", "csrf_token": self._csrf()})
        self.assertEqual(resposta.status_code, 401)
        self.assertIn("E-mail ou senha incorretos.", resposta.get_data(as_text=True))


class TravaDoSistemaInternoTestCase(_ComBanco):
    # 6: a trava agora falha fechada: só SISTEMA_INTERNO=true liga o sistema interno
    def test_06_qualquer_valor_diferente_de_true_mantem_fechado(self) -> None:
        for valor in (None, "", "1", "sim", "on", "false", "yes"):
            extra = {"PYTHON_SECRET_KEY": CHAVE_DE_TESTE}
            if valor is not None:
                extra["SISTEMA_INTERNO"] = valor
            cliente = criar_app(self.db_path, **extra).test_client()
            with self.subTest(valor=valor):
                self.assertEqual(cliente.get("/").status_code, 200)
                for rota in ("/login", "/painel", "/api/clientes", "/api/health"):
                    self.assertEqual(cliente.get(rota).status_code, 404, rota)

    def test_06_modo_publico_antigo_nao_abre_mais_nada(self) -> None:
        cliente = criar_app(self.db_path, VERCEL="1", MODO_PUBLICO="false").test_client()
        self.assertEqual(cliente.get("/api/clientes").status_code, 404)
        self.assertEqual(cliente.get("/api/clientes", headers={"X-MFV-Role": "SOCIO"}).status_code, 404)

    def test_10_cabecalhos_do_site_publico(self) -> None:
        resposta = criar_app(self.db_path, VERCEL="1").test_client().get("/")
        self.assertIn("frame-ancestors 'none'", resposta.headers["Content-Security-Policy"])
        self.assertIn("form-action 'self' https://api.whatsapp.com", resposta.headers["Content-Security-Policy"])
        self.assertIn("max-age=", resposta.headers["Strict-Transport-Security"])
        self.assertIsNone(resposta.headers.get("X-Powered-By-Backend"))
        self.assertIsNone(resposta.headers.get("Access-Control-Allow-Origin"))
        self.assertIsNone(resposta.headers.get("Access-Control-Allow-Credentials"))

    def test_10_og_image_nao_usa_o_host_da_requisicao(self) -> None:
        cliente = criar_app(self.db_path).test_client()
        html = cliente.get("/", headers={"Host": "site-falso.example"}).get_data(as_text=True)
        self.assertNotIn("site-falso.example", html)
        self.assertIn('content="https://mfv.edivaldodev.online/static/img/compartilhar-mfv.jpg"', html)

    def test_10_rodape_so_mostra_area_restrita_com_o_sistema_interno(self) -> None:
        publico = criar_app(self.db_path).test_client().get("/").get_data(as_text=True)
        self.assertNotIn("Área restrita da equipe", publico)
        interno = criar_app(self.db_path, **AMBIENTE_SISTEMA_INTERNO).test_client().get("/").get_data(as_text=True)
        self.assertIn("Área restrita da equipe", interno)


if __name__ == "__main__":
    unittest.main()
