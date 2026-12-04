from fastapi import FastAPI,Depends
from pydantic import BaseModel,EmailStr

app=FastAPI()

class UserSignup(BaseModel):
    username: str
    email: EmailStr
    password: str

class Settings(BaseModel):
    app_name: str = "Rounak"
    admin_email: EmailStr = "admin@gmail.com"

def get_settings():
    return Settings