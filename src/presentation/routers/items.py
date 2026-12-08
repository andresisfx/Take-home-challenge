from fastapi import APIRouter, Depends, HTTPException

from src.application.use_cases.items import (
    CreateItemUseCase,
    DeleteItemByIdUseCase,
    GetItemByIdUseCase,
    GetItemUseCase,
    UpdateItemUseCase,
)
from src.presentation.schemas.item import ItemCreate, ItemResponse, ItemUpdate

router = APIRouter()



@router.get('/')
def get_all_items(
     use_case: GetItemUseCase = Depends(GetItemUseCase)
     ):
    
    return use_case.execute()


@router.get('/{item_id}')
def get_item_by_id(
    item_id: int,
    use_case: GetItemByIdUseCase = Depends(GetItemByIdUseCase)
    ):
    
    try:
        return use_case.execute(item_id)
    except ValueError as e:
        raise HTTPException(status_code= 404, detail=str(e) )  


@router.post("/",response_model=ItemResponse)
def create_item(
    data: ItemCreate,
    use_case: CreateItemUseCase = Depends(CreateItemUseCase)
    ):
    
    return use_case.execute(data)



@router.put("/{item_id}")
def update_item(
    item_id: int, data: ItemUpdate,
     use_case: UpdateItemUseCase = Depends(UpdateItemUseCase)
     ):
   

    try:
        return use_case.execute(item_id, data)
    except ValueError as e:
        raise HTTPException(status_code= 404, detail=str(e)) 
         


@router.delete('/{item_id}')
def delete_item(
    item_id: int,
     use_case: DeleteItemByIdUseCase = Depends(DeleteItemByIdUseCase)
     ):
    
    try:
        return use_case.execute(item_id)
    except ValueError as e:
        raise HTTPException(status_code= 404, detail=str(e))   

