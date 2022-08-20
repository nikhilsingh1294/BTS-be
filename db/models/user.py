import enum

from db.db_setup import Base
from sqlalchemy import Column, Enum, ForeignKey, String, Text


class Role(enum.IntEnum):
    DEVELOPER = enum.auto()
    ADMIN = enum.auto()


class User(Base):
    __tablename__ = "Users"

    id = Column(String, primary_key=True, index=True)
    user_name = Column(String, unique=True, index=True)
    fname = Column(String)
    lname = Column(String)
    email = Column(String, unique=True, index=True)
    # hashed_password = Column(String)
    role = Column(Enum(Role))

    # profile = relationship("Profile", back_populates="user", uselist=False)


class Profile(Base):
    __tablename__ = "Profiles"

    id = Column(String, primary_key=True, index=True)
    fname = Column(String)
    lname = Column(String)
    bio = Column(Text, nullable=True)
    user_id = Column(String, ForeignKey("Users.id"), nullable=False)

    # user = relationship("User", back_populates="profile")
