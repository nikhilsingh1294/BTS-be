"""User endpoints for login, logout and user management"""

from typing import List

from db.db_setup import get_db
from fastapi import APIRouter, Depends, status
from schemas.users import User, UserCreate, UserUpdate
from sqlalchemy.orm import Session
from utils import users_crud

router = APIRouter(prefix="/api/v1/users", tags=["users"])


@router.get("/", response_model=List[User], status_code=status.HTTP_200_OK)
async def get_all_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return users_crud.get_users(db, skip=skip, limit=limit)


@router.get("/{user_name}", response_model=User, status_code=status.HTTP_200_OK)
async def get_a_user(user_name: str, db: Session = Depends(get_db)):
    return users_crud.get_user_by_user_name(db, user_name=user_name)


@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_new_user(new_user_details: UserCreate, db: Session = Depends(get_db)):
    new_user = users_crud.create_user(db, new_user_details=new_user_details)
    return new_user


@router.patch("/{user_name}", response_model=User, status_code=status.HTTP_200_OK)
async def update_a_user(
    user_name: str, user_params: UserUpdate, db: Session = Depends(get_db)
):
    updated_user = users_crud.update_user(
        db, user_name=user_name, user_params=user_params
    )
    return updated_user
