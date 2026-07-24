import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "endpoint,expected_key,expected_val",
    [
        ("/", "message", "Ticket Management API is running"),
        ("/ready", "status", "ready"),
    ],
)
async def test_system_endpoints(endpoint, expected_key, expected_val):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.get(endpoint)

    assert response.status_code == 200
    assert response.json()[expected_key] == expected_val
