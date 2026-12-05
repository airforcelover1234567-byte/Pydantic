from pydantic import BaseModel
import json

with open("tools.json","r") as f:
    data=json.load(f)