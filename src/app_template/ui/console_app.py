from __future__ import annotations

from app_template.config.settings import Settings
from app_template.domain.models import ProcessRequest
from app_template.services.sample_service import SampleService


class ConsoleApplication:
    def __init__(self, settings: Settings, service: SampleService) -> None:
        self.settings = settings
        self.service = service

    def run(self) -> None:
        request = ProcessRequest(
            source="entrada_demo",
            process_name=self.settings.app_name,
        )
        result = self.service.execute(request)
        print(result.message)
