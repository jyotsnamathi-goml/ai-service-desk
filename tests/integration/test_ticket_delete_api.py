from uuid import uuid4
import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_delete_ticket_api_success():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        create_res = await client.post(
            "/tickets/",
            json={"title": "To Delete", "priority": "medium"},
        )
        ticket_id = create_res.json()["id"]

        delete_res = await client.delete(f"/tickets/{ticket_id}")

    assert delete_res.status_code == 200
    assert delete_res.json()["message"] == "Ticket deleted successfully"


@pytest.mark.asyncio
async def test_delete_ticket_api_not_found():
    random_id = str(uuid4())
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        delete_res = await client.delete(f"/tickets/{random_id}")

    assert delete_res.status_code == 404
