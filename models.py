class Product:
    id:int
    name:str
    quantity:int
    description:string
    price:float


    def __init__(self,id:int, name:str,quantity:int,description:str,price:float):
     self.id = id
     self.name = name
     self.quantity = quantity
     self.description = description
     self.price = price
