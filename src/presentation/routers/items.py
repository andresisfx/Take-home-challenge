from fastapi import APIRouter, Depends, HTTPException

from src.application.use_cases.items import (
    CreateItemUseCase,
    DeleteItemByIdUseCase,
    GetItemByIdUseCase,
    GetItemUseCase,
    UpdateItemUseCase,
)
from src.infrastructure.dependencies import (
    create_item_use_case,
    delete_item_use_case,
    get_item_by_id_use_case,
    get_item_use_case,
    update_item_use_case,
)
from src.presentation.schemas.item import ItemCreate, ItemResponse, ItemUpdate

router = APIRouter()



@router.get('/')
def get_all_items(
     use_case: GetItemUseCase = Depends(get_item_use_case)
     ):
    
    return use_case.execute()


@router.get('/{item_id}')
def get_item_by_id(
    item_id: int,
    use_case: GetItemByIdUseCase = Depends(get_item_by_id_use_case)
    ):
    
    try:
        return use_case.execute(item_id)
    except ValueError as e:
        raise HTTPException(status_code= 404, detail=str(e) )  


@router.post("/",response_model=ItemResponse,status_code=201)
def create_item(
    data: ItemCreate,
    use_case: CreateItemUseCase = Depends(create_item_use_case)
    ):
    
    return use_case.execute(data)



@router.put("/{item_id}")
def update_item(
    item_id: int, data: ItemUpdate,
     use_case: UpdateItemUseCase = Depends(update_item_use_case)
     ):
   

    try:
        return use_case.execute(item_id, data)
    except ValueError as e:
        raise HTTPException(status_code= 404, detail=str(e)) 
         


@router.delete('/{item_id}')
def delete_item(
    item_id: int,
     use_case: DeleteItemByIdUseCase = Depends(delete_item_use_case)
     ):
    
    try:
        return use_case.execute(item_id)
    except ValueError as e:
        raise HTTPException(status_code= 404, detail=str(e))   

