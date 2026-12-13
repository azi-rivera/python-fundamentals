school_name = "Boston High School"
total_students = 250
completed_surveys = 112
average_score = 4.2
survey_closed = True
remaining_students = total_students - completed_surveys
completion_rate = (completed_surveys / total_students) * 100

if completion_rate>40:
    print("Needs improvement")
elif completion_rate>70:
    print("Satisfactory")
else: 
    print("Excellent!")

print(school_name)
print(total_students)
print(completed_surveys)
print(average_score)
print(remaining_students)
print(completion_rate)
print(survey_closed)
