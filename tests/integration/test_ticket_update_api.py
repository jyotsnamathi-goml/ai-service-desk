from uuid import uuid4
import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "new_title,new_priority,new_status",
    [
        ("Updated Title", "high", "closed"),
        ("Reopened Issue", "low", "open"),
        ("Critical Fix", "high", "open"),
    ],
)
async def test_update_ticket_api_success(new_title, new_priority, new_status):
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
                "title": new_title,
                "priority": new_priority,
                "status": new_status,
            },
        )

    assert update_res.status_code == 200
    data = update_res.json()
    assert data["title"] == new_title
    assert data["priority"] == new_priority
    assert data["status"] == new_status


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
