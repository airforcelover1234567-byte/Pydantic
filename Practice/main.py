import json
from pydantic import BaseModel

class Address(BaseModel):
    city_name: str
    city_code: str

class User(BaseModel):
    name: str
    age: int
    is_active: bool=True
    user_address:Address
    price: float

user=User(
    name="Rounak Roy",
    age=14,
    is_active=True,
    user_address=Address(
        city_name="Kolkata",
        city_code="ABC7000"
    ),
    price= 10.99
)

with open("chodon.json","w") as f:
    data=json.dump(user.model_dump_json(),f,indent=4)
