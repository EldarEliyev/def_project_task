def calculate_final_grade(assignments: list,  exam: int, assignment_weight: int, exam_weight: int):
    result_total = sum(assignments)
    length = len(assignments)
    average = result_total / length
    result_task = average * assignment_weight / 100
    result_exam = exam * exam_weight / 100
    result = result_task + result_exam

    if result > 90:
        grade = "A"
    elif result > 80:
        grade = "B"
    elif result > 70:
        grade = "C"
    elif result > 60:
        grade = "D"
    else:
        grade = "F"
    
    return grade


print(calculate_final_grade([80, 90, 75], 85, 40, 60))   # B
print(calculate_final_grade([100, 95, 90], 92, 50, 50))  # A
print(calculate_final_grade([50, 60, 55], 58, 40, 60))   # F
print(calculate_final_grade([70, 75, 80], 72, 50, 50))   # C
print(calculate_final_grade([60, 65, 62], 68, 40, 60))   # D
