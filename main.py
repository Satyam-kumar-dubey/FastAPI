
from fastapi import FastAPI
from mockdata import Products

app = FastAPI()

@app.get("/")
def welcome():
    return "This is the Welcome Screen of our FastAPI server"

@app.get("/contact")
def contact_page():
    return "This is the Contact Page of our FastAPI server"

#Path Parameters 
@app.get("/products/{product_id}")
def get_products(product_id: int):
    
    for OneProduct in Products:
        if OneProduct["id"] == product_id:
            return OneProduct
    
    return {
        "message" : "Product not found"
    }
    
#Query Parameters
@app.get("/about")
def greet(name:str, age:int):
    return f"Hi {name} , Your age is {age}"