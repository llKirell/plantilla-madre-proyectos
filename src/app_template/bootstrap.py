from app_template.config.settings import Settings
from app_template.infrastructure.logging_setup import configure_logging
from app_template.infrastructure.storage.json_repository import JsonFileRepository
from app_template.services.sample_service import SampleService
from app_template.ui.console_app import ConsoleApplication


def create_application() -> ConsoleApplication:
    settings = Settings.from_env()
    configure_logging(settings)

    repository = JsonFileRepository(settings.output_dir / "sample_result.json")
    service = SampleService(repository=repository)
    return ConsoleApplication(settings=settings, service=service)
