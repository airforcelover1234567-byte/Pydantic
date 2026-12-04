from pydantic import BaseModel,Field,field_validator
import json

with open("program.json","r") as f:
    data=json.load(f)

class Message(BaseModel):
    role:str
    content:str=Field(...,min_length=1)

    @field_validator("role")
    @classmethod
    def role_check(cls,v):
        if v.lower() not in ["system","user","assistant"]:
            raise ValueError("Invalid Value")
        print("Please enter a proper value")

user_Message=Message(
    role=data["messages"]["role"],
    content=data["messages"]["content"]
)