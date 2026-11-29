from pydantic import BaseModel
from typing import List, Optional

class Address(BaseModel):
    street: str
    city: str
    postal_code: str

class User(BaseModel):
    id: int
    name: str
    address:Address

class Comment(BaseModel):
    id: int
    content: str
    replies: Optional[List['Comment']]= None

Comment.model_rebuild()

my_address=Address(
    street="123 somth",
    city="kolkata",
    postal_code="10001"
)

user=User(
    id=101,
    name="ROunak",
    address=my_address
)
my_comment=Comment(
    id=1,
    content="First Comment",
    replies=[
        Comment(id=2,content='reply1')
    ]
)