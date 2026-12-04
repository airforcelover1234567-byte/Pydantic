from fastapi import FastAPI,Depends
from pydantic import BaseModel,EmailStr

app=FastAPI()

class UserSignup(BaseModel):
    username: str
    email: EmailStr
    