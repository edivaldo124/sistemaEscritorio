"""Comandos CLI Flask da MFV Advocacia (Sousa - PB)."""

from __future__ import annotations

import click
from flask import Flask

from backend.auth import definir_senha
from backend.database import ensure_institutional_users, session_scope


def registrar_comandos(app: Flask) -> None:
    @app.cli.command("popular-institucional")
    def popular_institucional() -> None:
        """Garante os 3 perfis institucionais verificados da MFV Advocacia (zero dados fictícios)."""
        with session_scope() as session:
            ensure_institutional_users(session)
        click.echo(
            "Perfis institucionais verificados da MFV Advocacia (Sousa - PB) sincronizados com sucesso."
        )

    @app.cli.command("definir-senha")
    @click.argument("email")
    def comando_definir_senha(email: str) -> None:
        """Cadastra ou troca a senha de um usuário e encerra as sessões abertas dele.

        A senha é digitada sem aparecer na tela; nunca vai para o código nem para o histórico do terminal.
        """
        senha = click.prompt("Nova senha", hide_input=True, confirmation_prompt="Repita a senha")
        erro = definir_senha(email, senha)
        if erro:
            raise click.ClickException(erro)
        click.echo(f"Senha de {email.strip().lower()} gravada. As sessões abertas dessa conta foram encerradas.")
