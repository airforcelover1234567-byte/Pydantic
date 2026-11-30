from pydantic import BaseModel,model_validator,field_validator
from typing import List

def menu():
    print("1. Create a new agent")
    print("2. View all agents")
    print("3. View agent details")
    print("4. Update agent configuration")
    print("5. Execute an agent")
    print("6. View execution history")
    print("7. Delete an agent")
    print("8. Save and exit")

def Agent_tools():
    print("Tools")
    print("1.Web Search\n 2.Coding Agent\n 3.Research \n4.Calculator")

menu()
choice=int(input("Enter choice: "))

class Agent_Config(BaseModel):
    agent_id: int
    name: str
    tool_no: int
    tools: List[int]
    perms: List[str]
    memory: bool
    max_steps: int

    @field_validator("max_steps")
    @classmethod
    def neg_step(cls,value):
        if value<0:
            raise ValueError("Value cannot be negative")
        return value

    @field_validator("name")
    @classmethod
    def string_check(cls,value):
        if not value:
            raise ValueError("Name of Agent cannot be empty")
        return value

    @field_validator("tool_no")
    @classmethod
    def invalid_tool(clas,value):
        if value>4 or value<1:
            raise ValueError("Invalid Tool")
        return value

match choice:
    case 1:
        agent_id=int(input("Enter ID: "))
        name=str(input("Enter name: "))
        tools=[]
        Agent_tools()
        no_of_tools=int(input("Enter the number of tools you want: "))
        for i in range(no_of_tools):
            tool_no=int(input("Enter the tool number: "))
            tools.append(tool_no)
        