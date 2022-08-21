"""User endpoints for login, logout and user management"""

from typing import List

from db.db_setup import async_get_db, get_db
from fastapi import APIRouter, Depends, HTTPException, status
from schemas.tickets import Ticket
from schemas.users import User, UserCreate, UserUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import Session
from utils import users_crud
from utils.tickets_crud import get_user_tickets

router = APIRouter(prefix="/api/v1/users", tags=["users"])


@router.get("/", response_model=List[User], status_code=status.HTTP_200_OK)
async def get_all_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return users_crud.get_users(db, skip=skip, limit=limit)


@router.get("/{user_name}", response_model=User, status_code=status.HTTP_200_OK)
async def get_a_user(user_name: str, db: AsyncSession = Depends(async_get_db)):
    user = await users_crud.get_user_by_user_name(db, user_name=user_name)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return user


@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_new_user(new_user_details: UserCreate, db: Session = Depends(get_db)):
    if users_crud.get_user_by_user_name(db, new_user_details.user_name):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User name is already registered",
        )
    elif users_crud.get_user_by_email(db, new_user_details.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email is already registered",
        )
    new_user = users_crud.create_user(db, new_user_details=new_user_details)
    return new_user


@router.patch("/{user_name}", response_model=User, status_code=status.HTTP_200_OK)
async def update_a_user(
    user_name: str, user_params: UserUpdate, db: Session = Depends(get_db)
):
    if not users_crud.get_user_by_user_name(db, user_name=user_name):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )

    updated_user = users_crud.update_user(
        db, user_name=user_name, user_params=user_params
    )
    return updated_user


@router.get(
    "/{user_name}/tickets", response_model=List[Ticket], status_code=status.HTTP_200_OK
)
async def list_user_tickets(
    user_name: str, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)
):
    return get_user_tickets(db, user_name=user_name, skip=skip, limit=limit)
