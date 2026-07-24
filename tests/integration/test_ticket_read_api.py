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
        await client.post(
            "/tickets/",
            json={"title": "Ticket Two", "priority": "high"},
        )

        response = await client.get("/tickets/")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 2


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "filter_param,filter_val",
    [
        ("priority", "high"),
        ("priority", "low"),
        ("status", "open"),
    ],
)
async def test_get_tickets_filter_by_param(filter_param, filter_val):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        await client.post(
            "/tickets/",
            json={"title": "Filter Test Task", "priority": "high"},
        )
        response = await client.get(f"/tickets/?{filter_param}={filter_val}")

    assert response.status_code == 200
    data = response.json()
    assert all(ticket[filter_param] == filter_val for ticket in data)


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "title,priority",
    [
        ("Fetch Me Medium", "medium"),
        ("Fetch Me High", "high"),
    ],
)
async def test_get_ticket_by_id_success(title, priority):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        create_res = await client.post(
            "/tickets/",
            json={"title": title, "priority": priority},
        )
        ticket_id = create_res.json()["id"]

        response = await client.get(f"/tickets/{ticket_id}")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == ticket_id
    assert data["title"] == title


@pytest.mark.asyncio
async def test_get_ticket_by_id_not_found():
    random_id = str(uuid4())
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.get(f"/tickets/{random_id}")

    assert response.status_code == 404
