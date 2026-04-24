from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture(scope="function", autouse=True)
def reset_activities_state():
    """Keep tests isolated by restoring the in-memory database after each test."""
    snapshot = deepcopy(activities)
    yield
    activities.clear()
    activities.update(snapshot)


@pytest.fixture(scope="function")
def client():
    return TestClient(app)
