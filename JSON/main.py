import json

with open("STOP.json", "r") as f:
    data=json.load(f)
print(data)

with open("data2.json","w") as f:
    json.dump(data, f)
























# json_string="""{
#   "Students": [
#     {
#       "student_id": 101,
#       "name": "Aarav Sharma",
#       "age": 20,
#       "full_time": true
#     },
#     {
#       "student_id": 102,
#       "name": "Priya Patel",
#       "age": 22,
#       "full_time": false
#     },
#     {
#       "student_id": 103,
#       "name": "Rohan Das",
#       "age": 19,
#       "full_time": true
#     }
#   ]
# }"""

# data=json.loads(json_string) #This helps to load json strings
# print(data["Students"][0])

# data["test"]=True
# new_string=json.dumps(data,indent=2,sort_keys=True)
# print(new_string)