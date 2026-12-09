from src.application.use_cases.items import (
    CreateItemUseCase,
    DeleteItemByIdUseCase,
    GetItemByIdUseCase,
    GetItemUseCase,
    UpdateItemUseCase,
)
from src.infrastructure.repositories.item_repository import ItemRepositoryImpl


def get_item_use_case():
    repository = ItemRepositoryImpl()
    return GetItemUseCase(repository)

def get_item_by_id_use_case():
    repository = ItemRepositoryImpl()
    return GetItemByIdUseCase(repository)

def create_item_use_case():
    repository = ItemRepositoryImpl()
    return CreateItemUseCase(repository)

def update_item_use_case():
    repository = ItemRepositoryImpl()       
    return UpdateItemUseCase(repository)

def delete_item_use_case():
    repository = ItemRepositoryImpl()       
    return DeleteItemByIdUseCase(repository)
