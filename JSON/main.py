from pydantic import BaseModel,Field
import json

print("Enter JSON: ")
with open("json.json","r") as f:
    data=json.load(f)

class InterferenceRequest(BaseModel):
    model: str=Field(...,min_length=1)
    prompt: str =Field(...,min_length=5)
    temperature: float =Field(...,gt=0
                              ,le=2)
