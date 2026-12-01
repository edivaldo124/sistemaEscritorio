"""
Configuração global e dados institucionais verificados do escritório
MFV Advocacia (Melo Fernandes & Vasconcelos - Advogados Associados) — Sousa/PB.
Segue o padrão arquitetural dos projetos Flask do autor (config.py + servidor.py + modelos/ + dao/ + servicos/ + blueprints/ + templates/).
"""

from __future__ import annotations

import os
from pathlib import Path

from backend.config import (
    BACKEND_HOST,
    BACKEND_PORT,
    BASE_DIR,
    DEFAULT_SQLITE_PATH,
    FIRM_DATA,
    INSTITUTIONAL_USERS_SEED,
    cookie_seguro,
    get_database_url,
    sistema_interno_ligado,
)

DATABASE_URL = os.environ.get("DATABASE_URL") or get_database_url()
ESCRITORIO_FUSO = os.environ.get("ESCRITORIO_FUSO", "America/Recife")

__all__ = [
    "BACKEND_HOST",
    "BACKEND_PORT",
    "BASE_DIR",
    "DATABASE_URL",
    "DEFAULT_SQLITE_PATH",
    "ESCRITORIO_FUSO",
    "FIRM_DATA",
    "INSTITUTIONAL_USERS_SEED",
    "cookie_seguro",
    "get_database_url",
    "sistema_interno_ligado",
]
