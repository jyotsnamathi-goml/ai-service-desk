import uuid

from app.schemas.ticket_schema import CreateTicketRequest
from datetime import datetime
tickets = {}


def create_ticket(ticket: CreateTicketRequest):
    ticket_id = str(uuid.uuid4())

    new_ticket = {
        "id": uuid.UUID(ticket_id),
        "title": ticket.title,
        "priority": ticket.priority,
        "status": "open",
        "created_at": datetime.now()
    }

    tickets[ticket_id] = new_ticket

    return new_ticket


def get_all_tickets():
    return list(tickets.values())

def filter_tickets(status: str = None, priority: str = None):
    filtered_tickets = list(tickets.values())

    if status:
        filtered_tickets = [
            ticket for ticket in filtered_tickets
            if ticket["status"] == status
        ]

    if priority:
        filtered_tickets = [
            ticket for ticket in filtered_tickets
            if ticket["priority"] == priority
        ]

    return filtered_tickets

def get_ticket(ticket_id: str):
    return tickets.get(ticket_id)


def update_ticket(ticket_id: str, updated_data: dict):
    ticket = tickets.get(ticket_id)

    if not ticket:
        return None

    ticket.update(updated_data)

    return ticket


def delete_ticket(ticket_id: str):
    return tickets.pop(ticket_id, None)