from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from app_template.domain.models import ProcessResult


class JsonFileRepository:
    def __init__(self, output_path: Path) -> None:
        self.output_path = output_path
        self.output_path.parent.mkdir(parents=True, exist_ok=True)

    def save(self, result: ProcessResult) -> Path:
        payload = asdict(result)
        payload["created_at"] = result.created_at.isoformat()

        self.output_path.write_text(
            json.dumps(payload, ensure_ascii=True, indent=2),
            encoding="utf-8",
        )
        return self.output_path
