from fastapi import FastAPI
from models import Product
app=FastAPI()

@app.get("/")
def greet():
  print('on server')
  return "on client"

products=[
  Product(1,'Fan',23,'test product 1',1000),
  Product(2,'Bulb',29,'test product 2',2000)
]

@app.get("/products")
def get_all_products():
  return products