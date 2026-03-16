"""Shared path helpers for POE localization scripts."""

from __future__ import annotations

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
MANAGED_DIR = PROJECT_ROOT / "Managed"
LANGUAGE_REGISTRATION_DIR = PROJECT_ROOT / "data" / "localized" / "ez"
EZ_TEXT_DIR = PROJECT_ROOT / "data_expansion4" / "localized" / "ez"
GAME_DATA_ENV_VAR = "POE_GAME_DATA_DIR"


def resolve_game_root(explicit_path: str | None = None) -> Path | None:
    """Return the configured PillarsOfEternity_Data path, if provided."""
    candidate = explicit_path or os.environ.get(GAME_DATA_ENV_VAR, "")
    if not candidate:
        return None
    return Path(candidate).expanduser()
