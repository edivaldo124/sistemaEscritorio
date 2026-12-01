"""Serviço de Autenticação Institucional e Sessão Assinada."""

from backend.auth import (
    COOKIE_NAME,
    TOKEN_MAX_AGE_SECONDS,
    attach_session_cookie,
    authenticate_credentials,
    clear_session_cookie,
    create_session_token,
    definir_senha,
    encerrar_sessao,
    ip_do_cliente,
    resolve_current_user,
    validar_politica_de_senha,
    verify_session_token,
)

__all__ = [
    "COOKIE_NAME",
    "TOKEN_MAX_AGE_SECONDS",
    "attach_session_cookie",
    "authenticate_credentials",
    "clear_session_cookie",
    "create_session_token",
    "definir_senha",
    "encerrar_sessao",
    "ip_do_cliente",
    "resolve_current_user",
    "validar_politica_de_senha",
    "verify_session_token",
]
