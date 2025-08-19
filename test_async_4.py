import pytest
import asyncio
from unittest.mock import patch, AsyncMock
from async_4 import fetch, main

class MockResponse:
    def __init__(self, status=200):
        self.status = status

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, tb):
        pass

class MockSession:
    def __init__(self, status=200):
        self.status = status

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, tb):
        pass

    def get(self, url):
        return MockResponse(self.status)

@pytest.mark.asyncio
async def test_fetch_appends_result():
    results = []
    semaphore = asyncio.Semaphore(1)
    mock_session = MockSession(status=200)

    await fetch(mock_session, "https://example.com", semaphore, 1, results)
    assert results == ["Запрос 1: 200"]

@pytest.mark.asyncio
async def test_main_creates_results_file(tmp_path):
    output_file = tmp_path / "output.txt"
    total_requests = 5
    max_concurrent = 2

    with patch("async_4.aiohttp.ClientSession", return_value=MockSession()):
        await main("https://example.com", total_requests, max_concurrent, str(output_file))

    with open(output_file, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()

    assert len(lines) == total_requests
    assert all(line.startswith("Запрос") and line.endswith(": 200") for line in lines)
