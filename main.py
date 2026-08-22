
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def welcome():
    return "This is the Welcome Screen of our FastAPI server"

@app.get("/contact")
def contact_page():
    return "This is the Contact Page of our FastAPI server"