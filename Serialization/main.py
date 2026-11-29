from pydantic import BaseModel,ConfigDict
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

    model_config=ConfigDict(
        json_encoders={createdAT: lambda v: v.strftime
                       ("%D-%M-%Y ")}
    )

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

#Using model_dump() -> dict
python_dict=user.model_dump()
print(python_dict)

#Using model_dump_json()
json_str=user.model_dump_json()
print(json_str)