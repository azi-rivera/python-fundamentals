import csv

from survey_functions import validate_survey_data, calculate_response_rate, classify_response_rate

with open("schools.csv", "r") as file:
    reader = csv.DictReader(file)

    response_rates = []
    invalid_schools = 0
    combined_students = 0
    combined_surveys = 0

    for school in reader:
        try:
            total_students = int(school["total_students"])
            completed_surveys = int(school["completed_surveys"])
        except ValueError:
            print(school["name"],"Invalid number")
            invalid_schools += 1
            continue
        if not validate_survey_data(completed_surveys, total_students):
            print(school["name"], "Invalid entry")
            invalid_schools += 1
            continue
        response_rate = calculate_response_rate(completed_surveys, total_students)
        combined_students += total_students
        combined_surveys += completed_surveys
        response_rates.append(response_rate)
        classification = classify_response_rate(response_rate)
        print(f"{school['name']}: {response_rate:.2f}% - {classification}")
    print("\n ===== SURVEY SUMMARY =====\n")
    print(f"Total Schools: {len(response_rates)+(invalid_schools)}")
    print("Valid schools:", len(response_rates))
    print("Invalid schools:", invalid_schools)
    print("")
    if len(response_rates) > 0:
        avg = sum(response_rates)/len(response_rates)
        print(f"Average Response rate: {avg:.2f}%")
        print(f"Highest response rate: {max(response_rates):.2f}%")
        print(f"Lowest reponse rate: {min(response_rates):.2f}%")
        overall_rate = calculate_response_rate(combined_surveys,combined_students)
        print(f"Overall student response rate: {overall_rate:.2f}%")
    else:
        print("No valid survey data")

    print("\n\n==========================")