"""
Monta a aplicação Flask completa da MFV Advocacia (Sousa - PB):
- Rotas de API REST (/api/*)
- Blueprints de páginas (/inicio, /login, /painel, /clientes, /processos, /agenda, /documentos, /relatorios, /chat, /config)
- Filtros Jinja2, comandos CLI e cabeçalhos de segurança OWASP.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Optional

from flask import Flask, abort, jsonify, redirect, request, url_for

from backend.app import create_app as _create_api_app
from backend.config import ENDERECO_DO_SITE, chave_secreta_configurada, sistema_interno_ligado
from blueprints import (
    admin_bp,
    agenda_bp,
    auth_bp,
    chat_bp,
    clientes_bp,
    documentos_bp,
    processos_bp,
    publico_bp,
)
from comandos import registrar_comandos
from config import BACKEND_HOST, BACKEND_PORT, FIRM_DATA
from modelos import (  # noqa: F401
    CalendarEvent,
    Client,
    Document,
    InternalMessage,
    LegalProcess,
    LogAuditoria,
    ProcessMovement,
    User,
)
from servicos.autenticacao import resolve_current_user
from servicos.csrf import token_csrf
from servicos.erros import registrar_tratadores_de_erro
from servicos.formatacao import (
    formatar_cnj,
    formatar_data_hora,
    formatar_documento,
    formatar_moeda,
    rotulo_fase_processual,
    rotulo_status_processo,
)

BASE_DIR = Path(__file__).resolve().parent

# Abrem sem sessão quando o sistema interno está ligado (além do blueprint do site público).
ROTAS_SEM_LOGIN = {
    "static",
    "auth.pagina_login",
    "auth.pagina_recuperar",
    "auth_login",
    "healthcheck",
    "get_institucional",
}
# O sistema interno é da equipe. O papel CLIENTE (reservado a um futuro portal) só vê a própria conta.
PAPEIS_DA_EQUIPE = {"SOCIO", "ADVOGADO", "ASSISTENTE"}
ROTAS_DE_QUALQUER_USUARIO = {"auth.minha_conta", "auth.logout", "auth_me", "auth_logout"}


def criar_aplicacao(database_url: Optional[str] = None) -> Flask:
    sistema_interno = sistema_interno_ligado()
    if sistema_interno and len(chave_secreta_configurada()) < 32:
        raise RuntimeError(
            "SISTEMA_INTERNO=true exige PYTHON_SECRET_KEY com pelo menos 32 caracteres. "
            'Gere uma com: python3 -c "import secrets; print(secrets.token_hex(32))"'
        )

    app = _create_api_app(database_url)
    app.template_folder = str(BASE_DIR / "templates")
    app.static_folder = str(BASE_DIR / "static")

    # Registra blueprints de páginas organizados por domínio
    app.register_blueprint(publico_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(clientes_bp)
    app.register_blueprint(processos_bp)
    app.register_blueprint(agenda_bp)
    app.register_blueprint(documentos_bp)
    app.register_blueprint(chat_bp)

    # Registra filtros globais Jinja (mesmo padrão do SistemaPizzariaTO e clinica-vitta)
    app.jinja_env.filters["moeda"] = formatar_moeda
    app.jinja_env.filters["data_hora"] = formatar_data_hora
    app.jinja_env.filters["documento"] = formatar_documento
    app.jinja_env.filters["cnj"] = formatar_cnj
    app.jinja_env.filters["status_processo"] = rotulo_status_processo
    app.jinja_env.filters["fase_processual"] = rotulo_fase_processual
    app.jinja_env.globals["csrf_token"] = token_csrf
    app.jinja_env.globals["sistema_interno"] = sistema_interno
    app.jinja_env.globals["endereco_do_site"] = ENDERECO_DO_SITE

    @app.context_processor
    def injetar_contexto_global() -> Dict[str, Any]:
        usuario = resolve_current_user(request)
        return {
            "usuario_logado": usuario,
            "escritorio": FIRM_DATA,
        }

    # Padrão (inclusive na Vercel): só o site público e os estáticos respondem; /api/*, /login,
    # /painel etc. dão 404. O sistema interno só liga com SISTEMA_INTERNO=true; qualquer outro valor,
    # ou a falta da variável, mantém a trava fechada.
    if not sistema_interno:

        @app.before_request
        def somente_site_publico() -> None:
            if request.endpoint == "static" or request.blueprint == publico_bp.name:
                return None
            abort(404)

    # Negar por padrão: com o sistema interno ligado, tudo fora do site público e de ROTAS_SEM_LOGIN
    # exige sessão. Fica depois da trava acima, para que ela responda primeiro.
    @app.before_request
    def exigir_sessao() -> Any:
        if request.endpoint is None:  # endereço inexistente: deixa o 404 acontecer
            return None
        if request.blueprint == publico_bp.name or request.endpoint in ROTAS_SEM_LOGIN:
            return None
        usuario = resolve_current_user(request)
        if usuario is None:
            if request.path.startswith("/api/"):
                return jsonify({"error": "Faça login para continuar."}), 401
            return redirect(url_for("auth.pagina_login"))
        if usuario["role"] not in PAPEIS_DA_EQUIPE and request.endpoint not in ROTAS_DE_QUALQUER_USUARIO:
            abort(403)
        return None

    registrar_tratadores_de_erro(app)
    registrar_comandos(app)
    return app


app = criar_aplicacao()

if __name__ == "__main__":
    # Só nesta máquina; para expor na rede, use um servidor WSGI atrás de HTTPS.
    app.run(host="127.0.0.1", port=5002, debug=False)
