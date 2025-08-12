from typing import List, Optional

from fastapi import APIRouter, HTTPException, Query

from py_app.errors import CustomError
from py_app.logger import logger
from py_app.models.item import Item
from py_app.stores.items import items_db

router = APIRouter(prefix="/items", tags=["Items"])


@router.post("", response_model=Item, status_code=201)
def create_item(item: Item):
    item.gen_id()
    logger.info(f"Creating item {item.name}")
    if item.id in items_db:
        raise CustomError(message="Item id already exists")
    items_db[item.id] = item
    return item


@router.get("", response_model=List[Item])
def list_items(
    offset: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    tag: Optional[str] = None,
    sort_by: Optional[str] = Query(None, regex="^(name|price)$"),
    sort_dir: Optional[str] = Query(None, regex="^(asc|desc)$"),
):
    logger.info("Fetching list of items")
    results = list(items_db.values())

    if tag:
        results = [item for item in results if tag in item.tags]

    if sort_by:
        reverse = sort_dir == "desc"
        results.sort(key=lambda x: getattr(x, sort_by), reverse=reverse)

    return results[offset : offset + limit]


@router.get("/{item_id}", response_model=Item)
def get_item(item_id: str):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    logger.info(f"Fetching item with id {item_id}")
    return items_db[item_id]


@router.put("/{item_id}", response_model=Item)
def update_item(item_id: str, item: Item):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    logger.info(f"Updating item with id {item_id}")
    item.id = item_id
    items_db[item_id] = item
    return item


@router.delete("/{item_id}", status_code=204)
def delete_item(item_id):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    logger.info(f"Deleting item with id {item_id}")
    del items_db[item_id]
