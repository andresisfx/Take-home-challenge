from src.domain.repositories.item_repository import ItemRepository


class GetItemUseCase:
    def __init__(self, repository:ItemRepository):
        self.repository = repository
    def execute(self):
        return self.repository.get_all()

class GetItemByIdUseCase:
    def __init__(self, repository: ItemRepository):
        self.repository = repository
    def execute(self, id):
        return self.repository.get_by_id(id)
        

class CreateItemUseCase:
    def __init__(self, repository: ItemRepository):
        self.repository = repository
    def execute(self, data):
        return self.repository.create(data)

class UpdateItemUseCase:
    def __init__(self, repository: ItemRepository):
        self.repository = repository
    def execute(self, id, data):
        return self.repository.update(id,data)


class DeleteItemByIdUseCase:
    def __init__(self, repository: ItemRepository):
        self.repository = repository

    def execute(self, id):
        return self.repository.delete(id)
