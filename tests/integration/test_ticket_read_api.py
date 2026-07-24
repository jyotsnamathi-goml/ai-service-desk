from uuid import uuid4
import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_get_all_tickets_api():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        await client.post(
            "/tickets/",
            json={"title": "Ticket One", "priority": "low"},
        )
        response = await client.get("/tickets/")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


@pytest.mark.asyncio
async def test_get_ticket_by_id_success():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        create_res = await client.post(
            "/tickets/",
            json={"title": "Fetch Me", "priority": "medium"},
        )
        ticket_id = create_res.json()["id"]

        response = await client.get(f"/tickets/{ticket_id}")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == ticket_id
    assert data["title"] == "Fetch Me"
