from fastapi import APIRouter
from .schemas import Item, ItemCreate

router = APIRouter()

# Fake db for now
fake_items_db = []

@router.post("/items", response_model=Item)
def create_item(item: ItemCreate):
    # Simulate DB ID generation
    new_id = len(fake_items_db) + 1
    item_dict = item.model_dump()
    item_dict["id"] = new_id
    item_dict['owner_id'] = 1 # hardcoded for now
    fake_items_db.append(item_dict)
    return item_dict

@router.get("/items/", response_model=list[Item])
def read_items():
    return fake_items_db