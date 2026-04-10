from app_template.domain.models import ProcessRequest
from app_template.infrastructure.storage.json_repository import JsonFileRepository
from app_template.services.sample_service import SampleService


def test_sample_service_generates_success_result(tmp_path):
    repository = JsonFileRepository(tmp_path / "result.json")
    service = SampleService(repository=repository)

    result = service.execute(
        ProcessRequest(source="archivo_entrada.xlsx", process_name="Proceso Demo")
    )

    assert result.success is True
    assert "Proceso Demo" in result.message
