from uuid import uuid4
import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_update_ticket_api_success():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        create_res = await client.post(
            "/tickets/",
            json={"title": "Original Title", "priority": "low"},
        )
        ticket_id = create_res.json()["id"]

        update_res = await client.put(
            f"/tickets/{ticket_id}",
            json={
                "title": "Updated Title",
                "priority": "high",
                "status": "closed",
            },
        )

    assert update_res.status_code == 200
    data = update_res.json()
    assert data["title"] == "Updated Title"
    assert data["status"] == "closed"


@pytest.mark.asyncio
async def test_update_ticket_api_not_found():
    random_id = str(uuid4())
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.put(
            f"/tickets/{random_id}",
            json={
                "title": "Ghost Ticket",
                "priority": "medium",
                "status": "open",
            },
        )

    assert response.status_code == 404
