"""Settings from environment variables, validated once at start."""
from __future__ import annotations

import os
from typing import Literal

from pydantic import BaseModel


class Settings(BaseModel):
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"


def load_settings() -> Settings:
    names = {field: field.upper() for field in Settings.model_fields}
    return Settings(**{f: os.environ[n] for f, n in names.items() if os.environ.get(n)})
