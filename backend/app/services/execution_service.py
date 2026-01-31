import subprocess
import tempfile
import os
import shutil

class ExecutionService:
    @staticmethod
    def execute_python(code: str) -> str:
        with tempfile.NamedTemporaryFile(suffix=".py", mode="w", delete=False) as f:
            f.write(code)
            temp_file_path = f.name
        
        try:
            result = subprocess.run(
                ["python3", temp_file_path],
                capture_output=True,
                text=True,
                timeout=5
            )
            return result.stdout if result.returncode == 0 else result.stderr
        except subprocess.TimeoutExpired:
            return "Error: Execution timed out"
        finally:
            os.remove(temp_file_path)

    @staticmethod
    def execute_nodejs(code: str) -> str:
        with tempfile.NamedTemporaryFile(suffix=".js", mode="w", delete=False) as f:
            f.write(code)
            temp_file_path = f.name
        
        try:
            result = subprocess.run(
                ["node", temp_file_path],
                capture_output=True,
                text=True,
                timeout=5
            )
            return result.stdout if result.returncode == 0 else result.stderr
        except subprocess.TimeoutExpired:
            return "Error: Execution timed out"
        except FileNotFoundError:
            return "Error: Node.js is not installed on the server"
        finally:
            os.remove(temp_file_path)
