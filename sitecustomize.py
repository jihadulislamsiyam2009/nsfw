import sys
from pathlib import Path

backend_path = Path(__file__).resolve().parent / 'backend'
if backend_path.exists():
    sys.path.insert(0, str(backend_path))
