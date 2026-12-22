student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}

student_grades = {
 
}

for student in student_scores:
    if student_scores[student] < 70:
        print(f"{student}: Fail")
        student_grades[student] = "Fail"
    elif student_scores[student] > 71 and student_scores[student] < 80:
        print(f"{student}: Acceptable")
        student_grades[student] = "Acceptable"
    elif student_scores[student] > 81 and student_scores[student] < 90:
        print(f"{student}: Exceeds Expectations")
        student_grades[student] = "Exceeds Expectations"
    elif student_scores[student] > 91 and student_scores[student] < 100:
        print(f"{student}: Outstanding")
        student_grades[student] = "Outstanding"


print(student_grades)

