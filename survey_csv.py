import csv

from survey_functions import validate_survey_data, calculate_response_rate, classify_response_rate

with open("schools.csv", "r") as file:
    reader = csv.DictReader(file)

    response_rates = []

    for school in reader:
        try:
            total_students = int(school["total_students"])
            completed_surveys = int(school["completed_surveys"])
        except ValueError:
            print(school["name"],"Invalid number")
            continue
        if total_students <= 0 or completed_surveys < 0 or completed_surveys > total_students:
            print(school["name"], "Invalid entry")
            continue
        response_rate = (completed_surveys/total_students) * 100
        response_rates.append(response_rate)
        print(school["name"],response_rate)
    print(response_rates)
    if len(response_rates) > 0:
        avg = sum(response_rates)/len(response_rates)
        print(avg)
    else:
        print("No valid survey data")
