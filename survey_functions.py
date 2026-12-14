schools = [
    {"name": "School A", "total_students": 250, "completed_surveys": 187},
    {"name": "School B", "total_students": 300, "completed_surveys": 240},
    {"name": "School C", "total_students": 150, "completed_surveys": 45},
    {"name": "School D", "total_students": 0, "completed_surveys": 0},
    {"name": "School E", "total_students": 200, "completed_surveys": 250},
    {"name": "School F", "total_students": 180, "completed_surveys": -10},
    {"name": "School G", "total_students": 400, "completed_surveys": 280}
]

def calculate_response_rate(completed_surveys,total_students):
    result = (completed_surveys/total_students) * 100
    return result

def classify_response_rate(response_rate):
    if response_rate >= 80:
        return "Excellent"
    elif response_rate >= 60:
        return "Good"
    elif response_rate >= 40:
        return "Moderate"
    else:
        return "Low"

def validate_survey_data(completed_surveys, total_students):
    if total_students <= 0 or completed_surveys < 0 or completed_surveys > total_students:
        return False
    else:
        return True
if __name__ == "__main__":
    for school in schools:
        if not validate_survey_data(school["completed_surveys"],school["total_students"]):
            print(school["name"],"Error, invalid survey data")
            continue
        rate = calculate_response_rate(school["completed_surveys"],school["total_students"])
        classification = classify_response_rate(rate)
        print(school["name"], rate, classification)