fake_db: list[dict] = []


class GetItemUseCase:
    def execute(self):

        return fake_db


class GetItemByIdUseCase:
    def execute(self, id):
        founded_item = next((item for item in fake_db if id == item["id"]), None)
        if founded_item is None:
            raise ValueError("Item not found")
        return founded_item


class CreateItemUseCase:
    def execute(self, data):

        new_id = len(fake_db) + 1
        new_item = {"id": new_id, **data.model_dump()}

        fake_db.append(new_item)
        return new_item


class UpdateItemUseCase:
    def execute(self, id, data):

        founded_item = next((item for item in fake_db if id == item["id"]), None)
        if founded_item is None:
            raise ValueError("Item not found")

        founded_item.update(data.model_dump())
        return founded_item


class DeleteItemByIdUseCase:
    def execute(self, id):
        founded_item = next((item for item in fake_db if id == item["id"]), None)
        if founded_item is None:
            raise ValueError("Item not found")

        fake_db.remove(founded_item)

        return {"message": "Item succesfuly removed"}
