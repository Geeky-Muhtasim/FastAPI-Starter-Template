from fastapi import Depends
from sqlalchemy.orm import Session
from app.services.user_service import UserService
from app.services.item_service import ItemService
from app.repositories.user_repository import UserRepository
from app.core.db import get_db

def get_user_service(db: Session = Depends(get_db)):
    return UserService(UserRepository(db))

def get_item_service(db: Session = Depends(get_db)):
    return ItemService(db)
