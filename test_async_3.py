import pytest
from unittest.mock import patch
from async_3 import fetch_multiple

class MockResponse:
    async def text(self):
        return "OK"

class MockGetContextManager:
    async def __aenter__(self):
        return MockResponse()
    async def __aexit__(self, exc_type, exc, tb):
        pass

class MockSession:
    async def __aenter__(self):
        return self
    async def __aexit__(self, exc_type, exc, tb):
        pass
    def get(self, url):
        return MockGetContextManager()

@pytest.mark.asyncio
async def test_fetch_multiple():
    urls_count = 20
    with patch("async_3.aiohttp.ClientSession", return_value=MockSession()):
        results = await fetch_multiple(urls_count)
        assert results == ["OK"] * urls_count
