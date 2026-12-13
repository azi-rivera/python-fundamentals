school = {
    "name": "Boston High School",
    "total_students": 250,
    "completed_surveys": 187
}
response_rate = (school["completed_surveys"]/school["total_students"]) * 100
print(school["name"], response_rate)
