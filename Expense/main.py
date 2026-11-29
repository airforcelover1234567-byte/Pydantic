from pydantic import BaseModel,field_validator,model_validator

class Info(BaseModel):
    name: str
    birth_year: int

    @model_validator(mode="after")
    @classmethod
    def verify(cls, value):
        if 2026-value.birth_year>=18:
            print("Verification Successfull!")
        return value

name=str(input("Enter your name: "))
user_year=int(input("Enter your birth year: "))
user=Info(name=name,birth_year=user_year)