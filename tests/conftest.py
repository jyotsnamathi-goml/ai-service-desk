from datetime import datetime, timezone
from uuid import uuid4
from unittest.mock import AsyncMock, MagicMock

import pytest

from app.api.v1.tickets import service as api_ticket_service
from app.core.database import get_db
from app.main import app
from app.models.ticket_model import Ticket
from app.schemas.ticket_schema import (
    CreateTicketRequest,
    UpdateTicketRequest,
)
from app.services.ticket_service import TicketService


class InMemoryTicketRepository:

    def __init__(self):
        self.tickets = {}

    async def create(self, db, ticket: Ticket) -> Ticket:
        if not ticket.id:
            ticket.id = uuid4()
        if not getattr(ticket, "status", None):
            ticket.status = "open"
        if not getattr(ticket, "created_at", None):
            ticket.created_at = datetime.now(timezone.utc)
        self.tickets[ticket.id] = ticket
        return ticket

    async def get_all(
        self,
        db,
        status: str | None = None,
        priority: str | None = None,
    ) -> list[Ticket]:
        results = list(self.tickets.values())
        if status:
            results = [t for t in results if t.status == status]
        if priority:
            results = [t for t in results if t.priority == priority]
        return results

    async def get_by_id(self, db, ticket_id) -> Ticket | None:
        return self.tickets.get(ticket_id)

    async def update(self, db, ticket: Ticket) -> Ticket:
        if not getattr(ticket, "created_at", None):
            ticket.created_at = datetime.now(timezone.utc)
        self.tickets[ticket.id] = ticket
        return ticket

    async def delete(self, db, ticket: Ticket) -> None:
        self.tickets.pop(ticket.id, None)


@pytest.fixture(autouse=True)
def mock_api_repository():
    async def override_get_db():
        yield None

    app.dependency_overrides[get_db] = override_get_db

    repo = InMemoryTicketRepository()
    api_ticket_service.repository = repo

    yield repo

    app.dependency_overrides.clear()


@pytest.fixture
def mock_repository():
    repository = MagicMock()

    repository.create = AsyncMock()
    repository.get_all = AsyncMock()
    repository.get_by_id = AsyncMock()
    repository.update = AsyncMock()
    repository.delete = AsyncMock()

    return repository


@pytest.fixture
def ticket_service(mock_repository):
    service = TicketService()
    service.repository = mock_repository
    return service


@pytest.fixture
def sample_ticket():
    return Ticket(
        id=uuid4(),
        title="Sample Ticket",
        priority="high",
        status="open",
        created_at=datetime.now(timezone.utc),
    )


@pytest.fixture
def create_ticket_request():
    return CreateTicketRequest(
        title="Sample Ticket",
        priority="high",
    )


@pytest.fixture
def update_ticket_request():
    return UpdateTicketRequest(
        title="Updated Ticket",
        priority="medium",
        status="closed",
    )