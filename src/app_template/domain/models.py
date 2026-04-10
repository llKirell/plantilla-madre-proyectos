from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class ProcessRequest:
    source: str
    process_name: str
    created_at: datetime = field(default_factory=datetime.now)


@dataclass(slots=True)
class ProcessResult:
    process_name: str
    success: bool
    message: str
    created_at: datetime = field(default_factory=datetime.now)
