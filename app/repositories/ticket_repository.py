from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ticket_model import Ticket

class TicketRepository:

    async def create(self,db: AsyncSession,ticket: Ticket) -> Ticket:
        db.add(ticket)
        await db.flush()
        await db.refresh(ticket)
        return ticket

    async def get_all(self,db: AsyncSession,status: str | None = None,priority: str | None = None) -> list[Ticket]:
        query = select(Ticket)
        if status:
            query = query.where(Ticket.status == status)
        if priority:
            query = query.where(Ticket.priority == priority)
        result = await db.execute(query)
        return result.scalars().all()

    async def get_by_id(self,db: AsyncSession,ticket_id: UUID) -> Ticket | None:
        result = await db.execute(
            select(Ticket).where(Ticket.id == ticket_id)
        )
        return result.scalar_one_or_none()

    async def delete(self,db: AsyncSession,ticket: Ticket,) -> None:
        await db.delete(ticket)

    async def update(self,db: AsyncSession,ticket: Ticket) -> Ticket:
        db.add(ticket)
        await db.flush()
        await db.refresh(ticket)
        return ticket