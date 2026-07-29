from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class User:
    id: int
    telegram_id: int
    username: str | None
    first_name: str
    language_code: str | None
    is_bot: bool
    created_at: datetime
    updated_at: datetime
