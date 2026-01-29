from dataclasses import dataclass


@dataclass
class ExecutionResult:
    execution_id: str
    stdout: str
    stderr: str
    exit_code: int


class ExecutionService:
    @staticmethod
    def execute(*, project_id: str, language: str, files: dict[str, str]) -> ExecutionResult:
        raise NotImplementedError("Execution service will be implemented in Phase 3")
