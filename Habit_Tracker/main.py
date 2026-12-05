from pydantic import BaseModel,Field
import json

print("Did you excercise today ?")
excercise=str(input("(True-Yes, False-No): "))
study_hours=int(input("How many hours did you study: "))
code_hours=int(input("How many hours did you code with focus: "))
excercise=excercise.lower()
tracker=[]

class Habit_Track(BaseModel):
    excercise:str=Field(...,min_length=1)
    study_hours:int
    code_hours:int

user_track=Habit_Track(excercise=excercise,study_hours=study_hours,code_hours=code_hours)
tracker.append(user_track.model_dump)
with open("habit_tracker.json","w") as f:
    habit_tracker=json.dump(tracker)