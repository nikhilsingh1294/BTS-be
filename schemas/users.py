"""Schema for user endpoints payload"""

from typing import Optional

from pydantic import BaseModel


class User(BaseModel):
    id: str
    user_name: str
    fname: str
    lname: str
    email: str
    role: int

    class Config:
        orm_mode = True


class UserCreate(BaseModel):
    fname: str
    lname: str
    user_name: str
    email: str
    role: int
    # password: str


class UserUpdate(BaseModel):
    fname: Optional[str] = None
    lname: Optional[str] = None
    user_name: Optional[str] = None
    email: Optional[str] = None
    role: Optional[int] = None
    # password: str


class UserLogin(BaseModel):
    user_name: str
    password: str
