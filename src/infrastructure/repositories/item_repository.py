from src.domain.entities.item import Item
from src.domain.repositories.item_repository import ItemRepository
from src.infrastructure.database import SessionLocal
from src.infrastructure.models.item import ItemModel


class ItemRepositoryImpl(ItemRepository):
    def get_all(self):
        db = SessionLocal()
        try:
           items = db.query(ItemModel).all() 
           print("here items",items)
           return [
                Item(
                    id=item.id,
                    name=item.name,
                    description=item.description,
                    price=item.price
                )
                for item in items
            ]
        finally:
           db.close() 

    def get_by_id(self,id):
        db = SessionLocal()
        try:
            founded_item= db.query(ItemModel).filter_by(id=id).first()
            if founded_item is None:
               raise ValueError("Item not found")
            return Item(
                id=founded_item.id,
                name=founded_item.name,
                description=founded_item.description,
                price=founded_item.price
            )
 
        finally:
           db.close() 
        

    def create(self, item: Item) -> Item:
        db = SessionLocal()
        try:
           db_item = ItemModel(
               name = item.name,
               description = item.description,
               price = item.price
           )  
           db.add(db_item)
           db.commit()
           db.refresh(db_item)
           return Item(
                    id=db_item.id,
                    name=db_item.name,
                    description=db_item.description,
                    price=db_item.price
                  )
        except Exception:
            db.rollback() 
            raise                  
        finally:
           db.close()   
    
    def update(self, id, item):
        db = SessionLocal()
        try:
            founded_item = db.query(ItemModel).filter_by(id=id).first()
            if founded_item is None:
                raise ValueError("Item  Not found")
            founded_item.name = item.name
            founded_item.description = item.description
            founded_item.price = item.price
           
            db.commit()
            db.refresh(founded_item)
            return Item(
                id=founded_item.id,
                name=founded_item.name,
                description=founded_item.description,
                price=founded_item.price               
            )
        except Exception:
             db.rollback()
             raise
        finally:
             db.close()             

    def delete(self,id):
        db = SessionLocal()
        try:
            founded_item = db.query(ItemModel).filter_by(id=id).first()
            if founded_item is None:
                raise ValueError("Item not found")         
            db.delete(founded_item)
            db.commit()    
            return {"message": "Item succesfuly removed "}
        except Exception:
            db.rollback() 
            raise   

        finally:
            db.close()    