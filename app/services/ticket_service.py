from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import TicketNotFoundError
from app.models.ticket_model import Ticket
from app.repositories.ticket_repository import TicketRepository
from app.schemas.ticket_schema import (CreateTicketRequest,UpdateTicketRequest)


class TicketService:
    def __init__(self):
        self.repository = TicketRepository()

    async def create_ticket(self,db: AsyncSession,ticket_data: CreateTicketRequest,) -> Ticket:
        ticket = Ticket(
            title=ticket_data.title,
            priority=ticket_data.priority,
        )

        return await self.repository.create(db, ticket)

    async def get_all_tickets(self,db: AsyncSession,status: str | None = None,priority: str | None = None) -> list[Ticket]:
        return await self.repository.get_all(
            db=db,
            status=status,
            priority=priority,
        )

    async def get_ticket(self,db: AsyncSession,ticket_id: UUID,) -> Ticket:
        ticket = await self.repository.get_by_id(db, ticket_id)

        if ticket is None:
            raise TicketNotFoundError()

        return ticket

    async def update_ticket(self,db: AsyncSession,ticket_id: UUID,ticket_data: UpdateTicketRequest,) -> Ticket:
        ticket = await self.repository.get_by_id(db, ticket_id)

        if ticket is None:
            raise TicketNotFoundError()

        ticket.title = ticket_data.title
        ticket.priority = ticket_data.priority
        ticket.status = ticket_data.status

        return await self.repository.update(db, ticket)

    async def delete_ticket(self,db: AsyncSession,ticket_id: UUID,) -> bool:
        ticket = await self.repository.get_by_id(db, ticket_id)
        if ticket is None:
            raise TicketNotFoundError()

        await self.repository.delete(db, ticket)
        return True