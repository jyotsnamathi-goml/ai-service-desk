import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "title,priority",
    [
        ("API Integration Test", "high"),
        ("Low Priority Bug", "low"),
        ("Medium Severity Issue", "medium"),
    ],
)
async def test_create_ticket_api_success(title, priority):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.post(
            "/tickets/",
            json={"title": title, "priority": priority},
        )

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == title
    assert data["priority"] == priority
    assert data["status"] == "open"
    assert "id" in data


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "payload",
    [
        {"priority": "high"},
        {"title": "No Priority"},
        {"title": "   ", "priority": "low"},
        {"title": "ab", "priority": "medium"},
    ],
)
async def test_create_ticket_api_invalid_payload(payload):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.post(
            "/tickets/",
            json=payload,
        )

    assert response.status_code == 422
