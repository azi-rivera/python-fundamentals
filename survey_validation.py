total_students = 3
completed_surveys = 2

if total_students <= 0:
    print("Invalid student population")
elif completed_surveys < 0:
    print("Invalid survey count")
elif completed_surveys > total_students:
    print("Survey count exceeds population")
else:
    print("No problem gangalanche")