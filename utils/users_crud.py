from uuid import uuid4

from db.models.user import User
from schemas.users import UserCreate, UserUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import Session


def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


# def get_user_by_user_name(db: Session, user_name: str):
#     return db.query(User).filter(User.user_name == user_name).first()


async def get_user_by_user_name(db: AsyncSession, user_name: str):
    query = select(User).where(User.user_name == user_name)
    result = await db.execute(query)
    return result.scalar_one_or_none()


def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(User).offset(skip).limit(limit).all()


def create_user(db: Session, new_user_details: UserCreate):
    new_user_id = str(uuid4())
    # fake_hashed_password = user.password + "notreallyhashed"
    new_user = User(
        id=new_user_id,
        user_name=new_user_details.user_name,
        fname=new_user_details.fname,
        lname=new_user_details.lname,
        email=new_user_details.email,
        role=new_user_details.role
        # hashed_password=fake_hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def update_user(db: Session, user_name: str, user_params: UserUpdate):
    user_to_update = db.query(User).filter(User.user_name == user_name).first()
    user_params = user_params.dict(exclude_unset=True)
    for param, val in user_params.items():
        if val:
            setattr(user_to_update, param, val)
    db.commit()
    db.refresh(user_to_update)
    return user_to_update


# def get_items(db: Session, skip: int = 0, limit: int = 100):
#     return db.query(models.Item).offset(skip).limit(limit).all()


# def create_user_item(db: Session, item: schemas.ItemCreate, user_id: int):
#     db_item = models.Item(**item.dict(), owner_id=user_id)
#     db.add(db_item)
#     db.commit()
#     db.refresh(db_item)
#     return db_item
