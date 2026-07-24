import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_create_ticket_api_success():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.post(
            "/tickets/",
            json={"title": "API Integration Test", "priority": "high"},
        )

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "API Integration Test"
    assert data["priority"] == "high"
    assert data["status"] == "open"
    assert "id" in data


@pytest.mark.asyncio
async def test_create_ticket_api_invalid_payload():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.post(
            "/tickets/",
            json={"priority": "high"},
        )

    assert response.status_code == 422
