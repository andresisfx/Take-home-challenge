class Item:
    def __init__(self,id,name,description,price):
        if price < 0 :
            raise ValueError("Price can not be negative")

        self.id = id
        self.name = name
        self.description = description
        self.price = price    
