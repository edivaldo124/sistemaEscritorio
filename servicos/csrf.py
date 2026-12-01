"""Token CSRF dos formulários HTML (login e logout), guardado na sessão assinada do Flask.

A API JSON não precisa dele: exige Content-Type application/json (o navegador faz preflight) e o
cookie de sessão é SameSite=Lax.
"""

from __future__ import annotations

import hmac
import secrets

from flask import abort, request, session

CAMPO_CSRF = "csrf_token"


def token_csrf() -> str:
    if CAMPO_CSRF not in session:
        session[CAMPO_CSRF] = secrets.token_urlsafe(32)
    return session[CAMPO_CSRF]


def conferir_csrf() -> None:
    esperado = session.get(CAMPO_CSRF, "")
    enviado = request.form.get(CAMPO_CSRF, "")
    if not esperado or not hmac.compare_digest(esperado, enviado):
        abort(400)
