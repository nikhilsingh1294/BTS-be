from uuid import uuid4

from db.models.ticket import Ticket
from fastapi import HTTPException, status
from schemas.tickets import TicketCreate, TicketUpdate
from sqlalchemy.orm import Session

from utils.users_crud import get_user_by_user_name


def get_tickets(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Ticket).offset(skip).limit(limit).all()


def get_user_tickets(db: Session, user_name: str, skip: int = 0, limit: int = 100):
    user_tickets = db.query(Ticket).filter(Ticket.owner == user_name).all()
    return user_tickets


def get_ticket(db: Session, ticket_id: str):
    return db.query(Ticket).filter(Ticket.id == ticket_id).first()


def create_ticket(db: Session, new_ticket_details: TicketCreate):
    if not get_user_by_user_name(db, new_ticket_details.owner):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Failed to create ticket. User not found.",
        )
    new_ticket_id = str(uuid4())
    new_ticket = Ticket(
        id=new_ticket_id,
        title=new_ticket_details.title,
        desc=new_ticket_details.desc,
        ticket_type=new_ticket_details.ticket_type,
        sev=new_ticket_details.sev,
        owner=new_ticket_details.owner,
    )
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
    return new_ticket


def update_ticket(db: Session, ticket_id: str, ticket_params: TicketUpdate):
    ticket_to_update = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    ticket_params = ticket_params.dict(exclude_unset=True)
    for param, val in ticket_params.items():
        if val:
            setattr(ticket_to_update, param, val)
    db.commit()
    db.refresh(ticket_to_update)
    return ticket_to_update
