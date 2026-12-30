"""The shapes that cross this service's boundary. Everything inside trusts them."""
from __future__ import annotations

from typing import Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict


class Item(BaseModel):
    model_config = ConfigDict(extra="forbid")

    schema_version: Literal["starter_service.item/1"]
    id: str
    title: str
    created_at: AwareDatetime
