import json

with open('State.json') as f:
    data=json.load(f)

for state in data['states']:
    del state['region']
    print(state['name'], state['capital'])

with open('new_region.json','w') as f:
    json.dump('region',f)




































# people_string = '''
# {
#     "people": [
#         {
#             "name": "John",
#             "age": 25,
#             "city": "New York",
#             "has_license": true
#         },
#         {
#             "name": "Sarah",
#             "age": 30,
#             "city": "London",
#             "has_license": true
#         },
#         {
#             "name": "Mike",
#             "age": 17,
#             "city": "Tokyo",
#             "has_license": false
#         }
#     ]
# }
# '''

# data = json.loads(people_string)
# print(type(data["people"]))
# # print(data)

# for person in data["people"]:
#     # print(person["name"])
#     del person["age"]

# new_string=json.dumps(data, indent=2, sort_keys=True)
# print(new_string)