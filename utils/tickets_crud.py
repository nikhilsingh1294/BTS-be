from uuid import uuid4

from db.models.ticket import Ticket
from schemas.tickets import TicketCreate, TicketUpdate
from sqlalchemy.orm import Session


def get_tickets(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Ticket).offset(skip).limit(limit).all()


def get_ticket(db: Session, ticket_id: str):
    return db.query(Ticket).filter(Ticket.id == ticket_id).first()


def create_ticket(db: Session, new_ticket_details: TicketCreate):
    new_ticket_id = str(uuid4())
    new_ticket = Ticket(
        id=new_ticket_id,
        title=new_ticket_details.title,
        desc=new_ticket_details.desc,
        ticket_type=new_ticket_details.ticket_type,
        sev=new_ticket_details.sev,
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
