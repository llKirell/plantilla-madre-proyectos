from __future__ import annotations

import logging

from app_template.config.settings import Settings


def configure_logging(settings: Settings) -> None:
    log_file = settings.log_dir / "app.log"
    logging.basicConfig(
        level=logging.DEBUG if settings.debug else logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )
