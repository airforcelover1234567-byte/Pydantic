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
        return v

user_message_2=Message(
    role=data["messages"][1]["role"],
    content=data["messages"][1]["content"]
)
user_message_3=Message(
    role=data["messages"][2]["role"],
    content=data["messages"][2]["content"]
)
user_message_4=Message(
    role=data["messages"][3]["role"],
    content=data["messages"][3]["content"]
)

class Gen_Config(BaseModel):
    temperature: float=Field(..., ge=0,le=2)
    max_tokens: int=Field(...,ge=1,le=4096)
    top_p: float=Field(...,gt=0,lt=1)

class Interference_Request(BaseModel):
    model:str
    messages: Message
    generation_config: Gen_Config

full_model=Interference_Request(
    model=data["model"],
    messages=Message(
    role=data["messages"][0]["role"],
    content=data["messages"][0]["content"]
    ),
    generation_config=Gen_Config(
    temperature=data["generation_config"]["temperature"],
    max_tokens=data["generation_config"]["max_tokens"],
    top_p=data["generation_config"]["top_p"]
)
) 