total_students = 300
completed_surveys = 400


if total_students > 0 and 0 <= completed_surveys <= total_students:
    response_rate = (completed_surveys/total_students) * 100
    print(response_rate)
    if response_rate >= 80:
            print("Excellent!")
    elif response_rate >= 60:
            print("Good")
    elif response_rate >= 40:
            print("Moderate")
    else:
            print("Low")
else:
    print("Invalid survey data. Please check student and survey counts")



