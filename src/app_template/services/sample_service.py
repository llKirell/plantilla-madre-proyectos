from __future__ import annotations

from app_template.domain.models import ProcessRequest, ProcessResult
from app_template.shared.contracts import ResultRepository


class SampleService:
    def __init__(self, repository: ResultRepository) -> None:
        self.repository = repository

    def execute(self, request: ProcessRequest) -> ProcessResult:
        if not request.source.strip():
            return ProcessResult(
                process_name=request.process_name,
                success=False,
                message="La fuente de datos no puede estar vacia.",
            )

        result = ProcessResult(
            process_name=request.process_name,
            success=True,
            message=f"Proceso '{request.process_name}' ejecutado para '{request.source}'.",
        )
        self.repository.save(result)
        return result
