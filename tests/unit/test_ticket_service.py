from types import SimpleNamespace
from uuid import uuid4
import pytest
from app.core.exceptions import TicketNotFoundError


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "title,priority",
    [
        ("Sample Ticket", "high"),
        ("Printer Issue", "low"),
        ("Network Error", "medium"),
        ("Database Outage", "high"),
        ("UI Layout Bug", "low"),
        ("Security Patch", "medium"),
    ],
)
async def test_create_ticket_success(
    ticket_service,
    mock_repository,
    sample_ticket,
    title,
    priority,
):
    request = SimpleNamespace(title=title, priority=priority)
    sample_ticket.title = title
    sample_ticket.priority = priority
    mock_repository.create.return_value = sample_ticket

    ticket = await ticket_service.create_ticket(
        db=None,
        ticket_data=request,
    )

    assert ticket.title == title
    assert ticket.priority == priority
    mock_repository.create.assert_called_once()


@pytest.mark.asyncio
async def test_create_ticket_repository_failure(
    ticket_service,
    mock_repository,
    create_ticket_request,
):
    mock_repository.create.side_effect = Exception("Database Error")

    with pytest.raises(Exception):
        await ticket_service.create_ticket(
            db=None,
            ticket_data=create_ticket_request,
        )


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "status,priority",
    [
        (None, None),
        ("open", None),
        (None, "high"),
        ("closed", "low"),
        ("open", "medium"),
        ("closed", "high"),
        ("open", "low"),
        (None, "medium"),
    ],
)
async def test_get_all_tickets_filters(
    ticket_service,
    mock_repository,
    sample_ticket,
    status,
    priority,
):
    mock_repository.get_all.return_value = [sample_ticket]

    tickets = await ticket_service.get_all_tickets(
        db=None,
        status=status,
        priority=priority,
    )

    assert len(tickets) == 1
    assert tickets[0] == sample_ticket
    mock_repository.get_all.assert_called_with(
        db=None,
        status=status,
        priority=priority,
    )


@pytest.mark.asyncio
async def test_get_all_tickets_empty(
    ticket_service,
    mock_repository,
):
    mock_repository.get_all.return_value = []

    tickets = await ticket_service.get_all_tickets(
        db=None,
    )

    assert tickets == []


@pytest.mark.asyncio
async def test_get_all_tickets_repository_failure(
    ticket_service,
    mock_repository,
):
    mock_repository.get_all.side_effect = Exception("Database Error")

    with pytest.raises(Exception):
        await ticket_service.get_all_tickets(
            db=None,
        )


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "title_arg",
    [
        "Target Ticket One",
        "Target Ticket Two",
    ],
)
async def test_get_ticket_success(
    ticket_service,
    mock_repository,
    sample_ticket,
    title_arg,
):
    sample_ticket.title = title_arg
    mock_repository.get_by_id.return_value = sample_ticket

    ticket = await ticket_service.get_ticket(
        db=None,
        ticket_id=sample_ticket.id,
    )

    assert ticket == sample_ticket
    assert ticket.title == title_arg
    mock_repository.get_by_id.assert_called_with(
        None,
        sample_ticket.id,
    )


@pytest.mark.asyncio
async def test_get_ticket_not_found(
    ticket_service,
    mock_repository,
):
    ticket_id = uuid4()
    mock_repository.get_by_id.return_value = None

    with pytest.raises(TicketNotFoundError):
        await ticket_service.get_ticket(
            db=None,
            ticket_id=ticket_id,
        )

    mock_repository.get_by_id.assert_called_once_with(
        None,
        ticket_id,
    )


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "title,priority,status",
    [
        ("Updated Ticket", "medium", "closed"),
        ("Reopened Ticket", "high", "open"),
        ("Low Priority Fix", "low", "closed"),
    ],
)
async def test_update_ticket_success(
    ticket_service,
    mock_repository,
    sample_ticket,
    title,
    priority,
    status,
):
    request = SimpleNamespace(title=title, priority=priority, status=status)
    mock_repository.get_by_id.return_value = sample_ticket
    mock_repository.update.return_value = sample_ticket

    ticket = await ticket_service.update_ticket(
        db=None,
        ticket_id=sample_ticket.id,
        ticket_data=request,
    )

    assert ticket.title == title
    assert ticket.priority == priority
    assert ticket.status == status


@pytest.mark.asyncio
async def test_update_ticket_not_found(
    ticket_service,
    mock_repository,
    update_ticket_request,
):
    ticket_id = uuid4()
    mock_repository.get_by_id.return_value = None

    with pytest.raises(TicketNotFoundError):
        await ticket_service.update_ticket(
            db=None,
            ticket_id=ticket_id,
            ticket_data=update_ticket_request,
        )


@pytest.mark.asyncio
async def test_delete_ticket_success(
    ticket_service,
    mock_repository,
    sample_ticket,
):
    mock_repository.get_by_id.return_value = sample_ticket
    mock_repository.delete.return_value = None

    result = await ticket_service.delete_ticket(
        db=None,
        ticket_id=sample_ticket.id,
    )

    assert result is True


@pytest.mark.asyncio
async def test_delete_ticket_not_found(
    ticket_service,
    mock_repository,
):
    ticket_id = uuid4()
    mock_repository.get_by_id.return_value = None

    with pytest.raises(TicketNotFoundError):
        await ticket_service.delete_ticket(
            db=None,
            ticket_id=ticket_id,
        )