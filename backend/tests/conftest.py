import os
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

DB_PATH = Path('/tmp/webide_test.db')

os.environ.setdefault('DATABASE_URL', f'sqlite+pysqlite:///{DB_PATH}')
os.environ.setdefault('JWT_SECRET', 'test-secret')
os.environ.setdefault('CORS_ORIGINS', 'http://localhost:3000')

# Ensure a clean DB before importing the app (startup creates tables)
if DB_PATH.exists():
    DB_PATH.unlink()

from app.main import app  # noqa: E402


@pytest.fixture()
def client() -> TestClient:
    with TestClient(app) as c:
        yield c
