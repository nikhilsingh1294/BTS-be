import enum

from db.db_setup import Base
from sqlalchemy import Column, Enum, ForeignKey, String


class TicketType(enum.IntEnum):
    BUG = enum.auto()
    ENHANCEMENT = enum.auto()
    TESTING = enum.auto()
    VULNERABILITY = enum.auto()


class Severity(enum.IntEnum):
    CRITICAL = enum.auto()
    MEDIUM = enum.auto()
    LOW = enum.auto()


class Ticket(Base):
    __tablename__ = "Tickets"

    id = Column(String, primary_key=True, index=True)
    title = Column(String)
    desc = Column(String)
    ticket_type = Column(Enum(TicketType))
    sev = Column(Enum(Severity))
    owner = Column(String, ForeignKey("Users.user_name"), nullable=False)
