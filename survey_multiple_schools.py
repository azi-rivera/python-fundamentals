schools = [
    {
        "name": "School A",
        "total_students": 250,
        "completed_surveys": 187
    },
    {
        "name": "School B",
        "total_students": 300,
        "completed_surveys": 240
    },
    {
        "name": "School C",
        "total_students": 150,
        "completed_surveys": 45
    },
]
for school in schools:
    response_rate = (school["completed_surveys"]/school["total_students"]) * 100
    print(school["name"], response_rate)