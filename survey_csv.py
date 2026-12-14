import csv

from survey_functions import validate_survey_data, calculate_response_rate, classify_response_rate

with open("schools.csv", "r") as file:
    reader = csv.DictReader(file)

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
        print(school["name"],response_rate)

