def calculate_homework(homework_assignments_arg):
    sum_of_grade = 0
    for grade in homework_assignments_arg:
        sum_of_grade += grade
    final_grade = sum_of_grade / len(homework_assignments_arg)
    print(f"Homework Average: {final_grade}")

