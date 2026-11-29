from pydantic import BaseModel,field_validator,model_validator,computed_field

def menu():
    print("EXPENSE SUMMARY")

class Check(BaseModel):
    num: int
    hotel_am: int
    paid_by1: str

num=int(input("Enter number of people: "))
group=[]
for i in range(num):
    val=str(input("Enter name: "))
    group.append(val)  

print("==EXPENSES==")
print("1. Hotel")
hotel_am=int(input("Enter the amount: "))
paid_by1=str(input("Enter the name: "))
if paid_by1 not in group:
    print("This person is not in the group")

