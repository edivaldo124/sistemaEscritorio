"""Apoio dos testes: monta a aplicação com o sistema interno ligado e faz login com senha."""

from __future__ import annotations

import os
from typing import Any, Dict
from unittest import mock

from flask import Flask
from flask.testing import FlaskClient

from backend.auth import definir_senha
from servidor import criar_aplicacao

CHAVE_DE_TESTE = "chave-de-teste-" + "0" * 48
SENHA_BARBARA = "Ipe-amarelo no sertao 2026"
SENHA_HIGOR = "Rio do Peixe cheio em marco"
SENHA_SECRETARIA = "Acude de Sao Goncalo sangrou"

AMBIENTE_SISTEMA_INTERNO: Dict[str, str] = {
    "SISTEMA_INTERNO": "true",
    "PYTHON_SECRET_KEY": CHAVE_DE_TESTE,
    "COOKIE_SECURE": "false",
}


def ambiente_limpo(**extra: str) -> Dict[str, str]:
    """Ambiente atual sem as variáveis que mudam o modo da aplicação, mais `extra`."""
    removidas = {"VERCEL", "RENDER", "SISTEMA_INTERNO", "MODO_PUBLICO", "PYTHON_SECRET_KEY", "NEXTAUTH_SECRET", "COOKIE_SECURE"}
    limpo = {k: v for k, v in os.environ.items() if k not in removidas}
    limpo.update(extra)
    return limpo


def criar_app(db_path: str, **extra: str) -> Flask:
    with mock.patch.dict(os.environ, ambiente_limpo(**extra), clear=True):
        return criar_aplicacao(f"sqlite:///{db_path}")


def criar_app_interno(db_path: str) -> Flask:
    app = criar_app(db_path, **AMBIENTE_SISTEMA_INTERNO)
    for email, senha in (
        ("barbara@mfv.adv.br", SENHA_BARBARA),
        ("higor@mfv.adv.br", SENHA_HIGOR),
        ("contato@mfv.adv.br", SENHA_SECRETARIA),
    ):
        assert definir_senha(email, senha) is None
    return app


def entrar(cliente: FlaskClient, email: str, senha: str) -> Any:
    return cliente.post("/api/auth/login", json={"email": email, "senha": senha})
