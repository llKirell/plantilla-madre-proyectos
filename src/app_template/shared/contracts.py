from __future__ import annotations

from pathlib import Path
from typing import Protocol

from app_template.domain.models import ProcessResult


class ResultRepository(Protocol):
    def save(self, result: ProcessResult) -> Path:
        ...
