from unittest.mock import patch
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


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "description,summary,response_text",
    [
        (
            "Cannot connect to company Wi-Fi since morning",
            "User cannot connect to Wi-Fi",
            "Check network adapter settings",
        ),
        (
            "Printer jammed on 3rd floor office",
            "Printer hardware issue",
            "Clear paper tray jam",
        ),
    ],
)
async def test_ai_summarize_endpoint(description, summary, response_text):
    mock_response = {
        "summary": summary,
        "suggested_response": response_text,
    }

    with patch(
        "app.api.v1.ai.service.summarize_ticket",
        return_value=mock_response,
    ):
        async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url="http://test",
        ) as client:
            response = await client.post(
                "/ai/summarize",
                json={
                    "ticket_description": description,
                },
            )

    assert response.status_code == 200
    data = response.json()
    assert data["summary"] == summary
    assert data["suggested_response"] == response_text
