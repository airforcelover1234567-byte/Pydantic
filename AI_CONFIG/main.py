from pydantic import BaseModel,field_validator
from typing import List

def menu():
    print("AI AGENT MANAGEMENT SYSTEM")
    print("1. Create a new agent")
    print("2. View all agents")
    print("3. View agent details")
    print("4. Update agent configuration")
    print("5. Execute an agent")
    print("6. View execution history")
    print("7. Delete an agent")
    print("8. Save and exit")

def tool_menu():
    print("TOOLS")
    print("1.Web Searcher")
    print("2.Coding Agent")
    print("3.Security Agent")
    print("4.Research Agent")

class Agent(BaseModel):
    agent_id: int
    name: str
    description: str
    tools: List[int]
    perms: List[int]
    memory: bool
    max_steps: int

    @field_validator("name")
    @classmethod
    def name_check(cls,v):
        if not v:
            raise ValueError("Agent names cannot be empty")
        return v

    @field_validator("max_steps")
    @classmethod
    def step_check(cls,v):
        if v<0:
            raise ValueError("Max steps cannot be in negative")
        return v

menu()
choice=int(input("Enter your choice: "))

match choice:
    case 1:
        print("========== CREATE NEW AGENT ==========")
        agent_id=int(input("Enter Agent ID: "))
        name=str(input("Enter name: "))
        description=str(input("Describe what your agent will do: "))

