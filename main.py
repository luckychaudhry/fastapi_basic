from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app=FastAPI()

@app.get("/")
def get_hello():
    return{
        "message":"hello"
    }
