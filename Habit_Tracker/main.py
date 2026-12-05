from pydantic import BaseModel,Field
import json
import os

print("Did you exercise today?")
exercise = input("(True-Yes, False-No): ").strip().lower()
study_hours = int(input("How many hours did you study: "))
code_hours = int(input("How many hours did you code with focus: "))
date = input("Enter date: ").strip()

user_track = {
    "exercise": exercise,
    "study_hours": study_hours,
    "code_hours": code_hours,
    "date": date,
}
file_path = "habit_tracker.json"
if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # If the file contains one old record, convert it to a list.
    if isinstance(data, dict):
        data = [data]
    elif not isinstance(data, list):
        raise ValueError("The JSON file must contain an object or a list.")
else:
    data = []
data.append(user_track)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)