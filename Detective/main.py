from pydantic import BaseModel,field_validator,model_validator
import json

def menu():
    print("DETECTIVE AGENCY SYSTEM")
    print("1. Create a new case")
    print("2. View all cases")
    print("3. View case details")
    print("4. Add a suspect")
    print("5. Add evidence")
    print("6. Add a witness")
    print("7. Update case status")
    print("8. Close a case")
    print("9. Save and Exit")

def priority():
    print("1.High")
    print("2.Medium")
    print("3.Low")

class Case(BaseModel):
    case_id: int
    case_name: str
    location: str
    description: str
    detective: str
    priority: int
    status: bool

retry=None
cases=[]
retry=int(input("Do you want to retry(1.Yes,2.No): "))
while(retry==1):
    retry=int(input("Do you want to retry(1.Yes,2.No): "))
    menu()
    choice=int(input("Enter your choice: "))

    match choice:
        case 1:
            print("NEW CASE")
            case_id=int(input("Enter case Id: "))
            case_name=str(input("Enter name of case: "))
            location=str(input("Enter location: "))
            description=str(input("Describe the case: "))
            priority()
            priority_choice=int(input("Enter your choice: "))
            detective=str(input("Enter the detective name: "))
            status=True
            case1=Case(case_id=case_id,case_name=case_name,location=location,description=description,
                    detective=detective,priority=priority_choice,status=status)
            cases.append(case1.model_dump())
            with open("cases.json","r") as f:
                json.load(cases)