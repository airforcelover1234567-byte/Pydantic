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

user_Message=Message(
    role=data["messages"][0]["role"],
    content=data["messages"][0]["content"]
)

class Gen_Config(BaseModel):
    temperature: float=Field(..., ge=0,le=2)
    max_tokens: int=Field(...,ge=1,le=4096)
    top_p: float=Field(...,gt=0,lt=1)

user_gen_congig=Gen_Config(
    temperature=data["generation_config"]["temperature"],
    max_tokens=data["generation_config"]["max_tokens"],
    top_p=data["generation_config"]["top_p"]
)