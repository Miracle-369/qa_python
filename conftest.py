import pytest
from tests import BooksCollector

@pytest.fixture
def collector():
    return BooksCollector()