schools = [
    {"name": "School A", "total_students": 250, "completed_surveys": 187},
    {"name": "School B", "total_students": 300, "completed_surveys": 240},
    {"name": "School C", "total_students": 150, "completed_surveys": 45},
    {"name": "School D", "total_students": 0, "completed_surveys": 0},
    {"name": "School E", "total_students": 200, "completed_surveys": 250},
    {"name": "School F", "total_students": 180, "completed_surveys": -10},
    {"name": "School G", "total_students": 400, "completed_surveys": 280}
]

for school in schools:
    if school["total_students"] <= 0 or school["completed_surveys"] < 0 or school["completed_surveys"] > school["total_students"]:
        print(school["name"], "Invalid survey data")
        continue
    response_rate = (school["completed_surveys"] / school["total_students"]) * 100
    if response_rate >= 80:
        print(school["name"], response_rate, "Excellent!")
    elif response_rate >= 60:
        print(school["name"], response_rate, "Good")
    elif response_rate >= 40:
        print(school["name"], response_rate, "Moderate")
    else:
        print(school["name"], response_rate, "Low")