from pathlib import Path


class WorkbookService:
    """Punto de entrada para futuros lectores y exportadores Excel."""

    def export(self, output_path: Path) -> Path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        return output_path
