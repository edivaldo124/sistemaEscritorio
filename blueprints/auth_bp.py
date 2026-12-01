"""
Blueprint de autenticação: login, recuperação de acesso, minha conta e logout.
Segue o padrão de templates do SistemaEXTREMETEAM (login.html, recuperar.html, pgUsuario.html).
"""

from __future__ import annotations

from typing import Any

from flask import Blueprint, make_response, redirect, render_template, request, url_for

from config import FIRM_DATA
from servicos.autenticacao import (
    attach_session_cookie,
    authenticate_credentials,
    clear_session_cookie,
    encerrar_sessao,
    ip_do_cliente,
    resolve_current_user,
)
from servicos.csrf import conferir_csrf

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def pagina_login() -> Any:
    if request.method == "POST":
        conferir_csrf()
        resultado = authenticate_credentials(
            request.form.get("email", ""), request.form.get("senha", ""), ip_do_cliente(request)
        )
        if resultado.erro or resultado.token is None:
            return render_template("auth/login.html", escritorio=FIRM_DATA, erro=resultado.erro), resultado.status
        resp = make_response(redirect(url_for("admin.painel")))
        return attach_session_cookie(resp, resultado.token)

    return render_template("auth/login.html", escritorio=FIRM_DATA)


@auth_bp.get("/recuperar")
def pagina_recuperar() -> Any:
    return render_template("auth/recuperar.html", escritorio=FIRM_DATA)


@auth_bp.get("/minha-conta")
@auth_bp.get("/config/perfil")
@auth_bp.get("/usuario")
def minha_conta() -> Any:
    usuario = resolve_current_user(request)
    if usuario is None:
        return redirect(url_for("auth.pagina_login"))
    return render_template(
        "auth/minha_conta.html",
        escritorio=FIRM_DATA,
        usuario_logado=usuario,
    )


@auth_bp.post("/logout")
def logout() -> Any:
    conferir_csrf()
    encerrar_sessao(request)
    resp = make_response(redirect(url_for("auth.pagina_login")))
    return clear_session_cookie(resp)
