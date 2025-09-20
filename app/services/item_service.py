from app.repositories.item_repository import ItemRepository
from sqlalchemy.orm import Session

class ItemService:
    def __init__(self, db: Session):
        self.repo = ItemRepository(db)

    def get_item(self, item_id: int):
        return self.repo.get_item(item_id)

    def create_item(self, item_data: dict):
        return self.repo.create_item(
            name=item_data["name"],
            description=item_data.get("description")
        )
