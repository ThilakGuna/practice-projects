import pytest
from fastapi.testclient import TestClient

from main import app
from database import get_db
from fake_db import FakeDB
import pytest


@pytest.fixture
def client():
    return TestClient(app)


def auth_headers():
    return {
        "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJUaGlsYWsiLCJleHAiOjE3NzQwNzIwMzd9.L6SY_mtwHDNkjRVMxycQnjyKm5u890MkMf68X3t8j50"
    }
