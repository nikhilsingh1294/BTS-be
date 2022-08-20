from typing import Optional

from pydantic import BaseModel


class Ticket(BaseModel):
    id: str
    title: str
    desc: str
    ticket_type: int
    sev: int
    owner: str

    class Config:
        orm_mode = True


class TicketCreate(BaseModel):
    title: str
    desc: str
    ticket_type: int
    sev: int
    owner: str


class TicketUpdate(BaseModel):
    title: Optional[str] = None
    desc: Optional[str] = None
    ticket_type: Optional[int] = None
    sev: Optional[int] = None
    owner: Optional[str] = None
