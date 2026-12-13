total_students = 250
completed_surveys = [187, 200, -10, 90, 300, 0, 250]


if total_students <= 0:
    print("Invalid survey data, cannot have 0 or negative students")
else:
    for surveys in completed_surveys:
        if surveys < 0 or surveys > total_students:
            print("Invalid survey data")
            continue
        response_rate = (surveys/total_students) * 100
        if response_rate >= 80:
            print(response_rate, "Excellent")
        elif response_rate >= 60:
            print(response_rate, "Good")
        elif response_rate >= 40:
            print(response_rate, "Moderate")
        else:
            print(response_rate, "Low")