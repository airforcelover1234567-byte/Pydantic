from pydantic import BaseModel,Field
import json
import os

print("Did you excercise today ?")
excercise=str(input("(True-Yes, False-No): "))
study_hours=int(input("How many hours did you study: "))
code_hours=int(input("How many hours did you code with focus: "))
date=str(input("Enter date: "))
excercise=excercise.lower()
class Habit_Track(BaseModel):
    excercise:str=Field(...,min_length=1)
    study_hours:int
    code_hours:int
    date:str

user_track=Habit_Track(excercise=excercise,study_hours=study_hours,code_hours=code_hours,date=date)

if os.path.exists("habit_tracker.json"):
    with open("habit_tracker.json","r") as f:
        tracker=json.load(user_track.model_dump())
else:
    tracker=[]
