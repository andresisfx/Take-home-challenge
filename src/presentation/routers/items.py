from fastapi import APIRouter, HTTPException

from src.presentation.schemas.item import ItemCreate, ItemResponse, ItemUpdate

router = APIRouter()

fake_db: list[dict] = []

@router.get('/')
def get_all_items():
    return fake_db

@router.get('/{item_id}')
def get_item_by_id(item_id:int):
    item = next((item for item in fake_db if item_id == item["id"]), None)  
    if item is None: 
       raise HTTPException(status_code=404, detail="Item not found")
    return item  

@router.post("/", response_model=ItemResponse)
def create_item(item: ItemCreate):
    new_id = len(fake_db) + 1
    new_item = { "id": new_id,**item.model_dump()}
    fake_db.append(new_item)
    return new_item

@router.put("/{item_id}")
def update_item(item_id:int, item_data: ItemUpdate):
    founded_item = next((item for item in fake_db if item_id == item["id"]),None)
    if founded_item is None:
       raise HTTPException(status_code=404, detail="Item not found")
    
    founded_item.update(item_data.model_dump())

    return founded_item

@router.delete('/{item_id}')
def delete_item(item_id:int):
    founded_item = next((item for item in fake_db if item_id == item["id"]),None)
    if founded_item is None: 
       raise HTTPException( status_code = 404 , detail= "Item not found")    
    
    fake_db.remove(founded_item)
    return {"message": "Item succesfuly removed"}


