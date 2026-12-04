from pydantic import BaseModel,field_validator
from typing import List
import json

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

class Agent(BaseModel):
    agent_id: int
    name: str
    description: str
    tool_no: int
    tools: List[int]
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

    @field_validator("tool_no")
    @classmethod
    def tool_no_check(cls,v):
        if v>5:
            raise ValueError("The number of tools are 5")
        return v

menu()
choice=int(input("Enter your choice: "))
tools=None
tool_list=["0.Web Searcher","1.Coding Agent","2.Security Agent","3.Research Agent","4.Generative Agent"]
agent_tools=[]
permissions=[]
Agents=[]

retry=int(input("Enter choice: "))

while(retry==1):
    match choice:
        case 1:
            print("========== CREATE NEW AGENT ==========")
            agent_id=int(input("Enter Agent ID: "))
            name=str(input("Enter name: "))
            description=str(input("Describe what your agent will do: "))
            tool_no=int(input("How many tools you want in your agent: "))
            for i in range(tool_no):
                tool_menu()
                for items in tool_list:
                    print(items)
                tool_choice=int(input("Enter your choice: "))
                tool_list.remove(tool_list[tool_choice])
                agent_tools.append(tool_choice)
            memory=bool(input("Do you want your agen to have memory(True/False): "))
            max_steps=int(input("Enter max steps of agent: "))
            user=Agent(
                agent_id=agent_id,
                name=name,
                description=description,
                tool_no=tool_no,
                tools=agent_tools,
                memory=memory,
                max_steps=max_steps
            )
            Agents.append(user.model_dump)
            with open("agents.json","r") as file:
                json.dump(Agents, file)

            
