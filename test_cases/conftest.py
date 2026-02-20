import os

# --------------------------------------------------
# 1. SET TEST DB URL FIRST (before any app imports)
# --------------------------------------------------
TEST_DATABASE_URL = os.getenv(
    "TEST_DATABASE_URL",
    "postgresql://neondb_owner:npg_5i8sgoRHzZeU@ep-polished-firefly-ai8w524e-pooler.c-4.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
)

os.environ["DATABASE_URL"] = TEST_DATABASE_URL


# --------------------------------------------------
# 2. NOW import app & db code
# --------------------------------------------------
import subprocess
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from main import app
from database import get_db


# --------------------------------------------------
# 3. Test engine & sessionmaker
# --------------------------------------------------
engine = create_engine(TEST_DATABASE_URL)

TestingSessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
)


# --------------------------------------------------
# 4. Run Alembic migrations ONCE
# --------------------------------------------------
@pytest.fixture(scope="session", autouse=True)
def setup_test_db():
    subprocess.run(["alembic", "upgrade", "head"], check=True)
    yield


# --------------------------------------------------
# 5. DB session per test
# --------------------------------------------------
@pytest.fixture
def db_session():
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.rollback()
        session.close()


# --------------------------------------------------
# 6. FastAPI client with DB override
# --------------------------------------------------
@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()