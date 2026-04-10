from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class Settings:
    app_name: str
    app_env: str
    debug: bool
    base_dir: Path
    data_dir: Path
    log_dir: Path
    output_dir: Path
    temp_dir: Path

    @classmethod
    def from_env(cls) -> "Settings":
        base_dir = Path(os.getenv("BASE_DIR", ".")).resolve()
        data_dir = (base_dir / os.getenv("DATA_DIR", "data")).resolve()
        log_dir = (base_dir / os.getenv("LOG_DIR", "logs")).resolve()
        output_dir = (base_dir / os.getenv("OUTPUT_DIR", "data/output")).resolve()
        temp_dir = (base_dir / os.getenv("TEMP_DIR", "data/temp")).resolve()

        for path in (data_dir, log_dir, output_dir, temp_dir):
            path.mkdir(parents=True, exist_ok=True)

        return cls(
            app_name=os.getenv("APP_NAME", "Mi Proyecto"),
            app_env=os.getenv("APP_ENV", "dev"),
            debug=os.getenv("APP_DEBUG", "true").lower() == "true",
            base_dir=base_dir,
            data_dir=data_dir,
            log_dir=log_dir,
            output_dir=output_dir,
            temp_dir=temp_dir,
        )
