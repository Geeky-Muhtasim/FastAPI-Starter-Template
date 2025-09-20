from fastapi import APIRouter, Depends
from app.services.user_service import UserService
from app.api.dependencies import get_user_service

router = APIRouter()

@router.get("/{user_id}")
def get_user(user_id: int, service: UserService = Depends(get_user_service)):
    return service.get_user(user_id)
