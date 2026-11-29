from pydantic import BaseModel
from typing import List 
from datetime import datetime

class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool= True
    createdAT: datetime
    address: Address
    tags: List[str]= []

#create a user instance
user=User(
    id=1,
    name="Rounak",
    email="@gmail.com",
    createdAT= datetime(2024,3,15,14,30),
    address=Address(
        street="moira street",
        city="Kolkata",
        zip_code="14uu14u"
    ),
    tage=["premium","vip"],
    is_active=True
)