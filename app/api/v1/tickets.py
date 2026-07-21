from fastapi import APIRouter, HTTPException

from app.schemas.ticket_schema import (
    CreateTicketRequest,
    UpdateTicketRequest,
    TicketResponse
)
from app.services.ticket_service import (
    create_ticket,
    delete_ticket,
    filter_tickets,
    get_all_tickets,
    get_ticket,
    update_ticket,
)
router = APIRouter(prefix="/tickets", tags=["Tickets"])


@router.post("/", response_model=TicketResponse)
def create(ticket: CreateTicketRequest):
    return create_ticket(ticket)


@router.get("/", response_model=list[TicketResponse])
def get_all(status: str = None, priority: str = None):

    if status or priority:
        return filter_tickets(status, priority)

    return get_all_tickets()


@router.get("/{ticket_id}")
def get_one(ticket_id: str):
    ticket = get_ticket(ticket_id)

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return TicketResponse(**ticket)


@router.put("/{ticket_id}")
def update(ticket_id: str, updated_data: UpdateTicketRequest):
    ticket = update_ticket(
        ticket_id,
        updated_data.model_dump(exclude_none=True)
    )

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return TicketResponse(**ticket)


@router.delete("/{ticket_id}")
def delete(ticket_id: str):
    ticket = delete_ticket(ticket_id)

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return {
        "message": "Ticket deleted successfully"
    }