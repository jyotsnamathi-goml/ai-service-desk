import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "initial_title,initial_priority,updated_title,updated_priority,updated_status",
    [
        (
            "E2E High Priority Ticket",
            "high",
            "Updated E2E Ticket",
            "medium",
            "closed",
        ),
        (
            "E2E Low Priority Bug",
            "low",
            "Resolved Low Priority Bug",
            "low",
            "closed",
        ),
    ],
)
async def test_ticket_workflow(
    initial_title,
    initial_priority,
    updated_title,
    updated_priority,
    updated_status,
):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        create_response = await client.post(
            "/tickets/",
            json={
                "title": initial_title,
                "priority": initial_priority,
            },
        )

        assert create_response.status_code == 201

        ticket = create_response.json()
        ticket_id = ticket["id"]

        get_response = await client.get(f"/tickets/{ticket_id}")

        assert get_response.status_code == 200
        assert get_response.json()["title"] == initial_title

        update_response = await client.put(
            f"/tickets/{ticket_id}",
            json={
                "title": updated_title,
                "priority": updated_priority,
                "status": updated_status,
            },
        )

        assert update_response.status_code == 200
        assert update_response.json()["title"] == updated_title
        assert update_response.json()["status"] == updated_status

        delete_response = await client.delete(f"/tickets/{ticket_id}")

        assert delete_response.status_code == 200
        assert delete_response.json()["message"] == "Ticket deleted successfully"

        verify_response = await client.get(f"/tickets/{ticket_id}")

        assert verify_response.status_code == 404