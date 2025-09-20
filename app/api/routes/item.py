from fastapi import APIRouter, Depends
from app.services.item_service import ItemService
from app.api.dependencies import get_item_service
from app.schemas.item_schema import ItemCreate, ItemResponse

router = APIRouter()

@router.get("/{item_id}", response_model=ItemResponse)
def get_item(item_id: int, service: ItemService = Depends(get_item_service)):
    return service.get_item(item_id)

@router.post("/", response_model=ItemResponse)
def create_item(data: ItemCreate, service: ItemService = Depends(get_item_service)):
    return service.create_item(data.dict())
