from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Literal
from fastapi import Query
from app.core.database import get_db
from app.schemas.ticket_schema import (
    CreateTicketRequest,
    UpdateTicketRequest,
    TicketResponse,
)
from app.services.ticket_service import TicketService

router = APIRouter(prefix="/tickets",tags=["Tickets"])

service = TicketService()
@router.post("/",response_model=TicketResponse,status_code=status.HTTP_201_CREATED,)
async def create_ticket(
    ticket: CreateTicketRequest,
    db: AsyncSession = Depends(get_db),
):
    return await service.create_ticket(db, ticket)

@router.get("/",response_model=list[TicketResponse])
async def get_all_tickets(
    status: Literal["open", "closed"] | None = Query(None),
    priority: Literal["low", "medium", "high"] | None = Query(None),
    db: AsyncSession = Depends(get_db),
):
    return await service.get_all_tickets(
        db=db,
        status=status,
        priority=priority,
    )

@router.get("/{ticket_id}",response_model=TicketResponse,)
async def get_ticket(
    ticket_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await service.get_ticket(db, ticket_id)


@router.put("/{ticket_id}",response_model=TicketResponse,)
async def update_ticket(
    ticket_id: UUID,
    request: UpdateTicketRequest,
    db: AsyncSession = Depends(get_db),
):
    return await service.update_ticket(db=db,ticket_id=ticket_id,ticket_data=request)


@router.delete("/{ticket_id}")
async def delete_ticket(
    ticket_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    await service.delete_ticket(db, ticket_id)
    return {
        "message": "Ticket deleted successfully"
    }