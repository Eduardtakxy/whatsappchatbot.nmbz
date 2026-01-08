import pytest
from fastapi.testclient import TestClient
from app import app
import os
from database import init_db


@pytest.fixture(autouse=True)
def prepare_db(tmp_path):
    # Ensure a clean SQLite DB for tests by removing file if it exists and initializing schema
    db_file = os.path.join(os.getcwd(), "whatsapp_banking.db")
    if os.path.exists(db_file):
        try:
            os.remove(db_file)
        except Exception:
            pass
    init_db()
    yield


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c
