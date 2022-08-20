"""The endpoints for handling all the ticket specific logic"""

from typing import List

from db.db_setup import get_db
from fastapi import APIRouter, Depends, HTTPException, status
from schemas.tickets import Ticket, TicketCreate, TicketUpdate
from sqlalchemy.orm import Session
from utils import tickets_crud

router = APIRouter(prefix="/api/v1/tickets", tags=["tickets"])


@router.get("/", response_model=List[Ticket], status_code=status.HTTP_200_OK)
async def get_all_tickets(
    skip: int = 0, limit: int = 100, db: Session = Depends(get_db)
):
    all_tickets = tickets_crud.get_tickets(db, skip=skip, limit=limit)
    return all_tickets


@router.get("/{ticket_id}", response_model=Ticket, status_code=status.HTTP_200_OK)
async def get_a_ticket(ticket_id: str, db: Session = Depends(get_db)):
    ticket = tickets_crud.get_ticket(db, ticket_id=ticket_id)
    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Ticket not found"
        )
    return ticket


@router.post("/", response_model=Ticket, status_code=status.HTTP_201_CREATED)
async def create_new_ticket(
    new_ticket_details: TicketCreate, db: Session = Depends(get_db)
):
    new_ticket = tickets_crud.create_ticket(db, new_ticket_details=new_ticket_details)
    return new_ticket


@router.patch("/{ticket_id}", response_model=Ticket, status_code=status.HTTP_200_OK)
async def update_a_ticket(
    ticket_id, ticket_params: TicketUpdate, db: Session = Depends(get_db)
):
    if not tickets_crud.get_ticket(db, ticket_id=ticket_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Ticket not found"
        )
    updated_ticket = tickets_crud.update_ticket(db, ticket_id, ticket_params)
    return updated_ticket
