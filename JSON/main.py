import json

people_string='''
{
    "employees": [
        {
            "id": 101,
            "name": "John Smith",
            "age": 28,
            "department": "Engineering",
            "skills": ["Python", "SQL", "Django"],
            "is_full_time": true,
            "salary": 75000
        },
        {
            "id": 102,
            "name": "Sarah Johnson",
            "age": 32,
            "department": "Data Science",
            "skills": ["Python", "Machine Learning", "Pandas"],
            "is_full_time": true,
            "salary": 85000
        },
        {
            "id": 103,
            "name": "Michael Brown",
            "age": 24,
            "department": "Design",
            "skills": ["Figma", "UI Design", "CSS"],
            "is_full_time": false,
            "salary": null
        },
        {
            "id": 104,
            "name": "Emily Davis",
            "age": 29,
            "department": "Engineering",
            "skills": ["JavaScript", "React", "Node.js"],
            "is_full_time": true,
            "salary": 80000
        }
    ],
    "company": {
        "name": "TechNova",
        "location": "Bangalore",
        "founded": 2015
    }
}
'''
data = json.loads(people_string)
print(type(data))
print(data)