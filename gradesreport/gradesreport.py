# Grade → Grade point
grade_points = {
    "A": 4.0,
    "B": 3.0,
    "C": 2.0,
    "D": 1.0,
    "F": 0.0
}

def calculate_gpa(student_id, results, students, courses):
    # check student
    student = None
    for s in students:
        if s["id"] == student_id:
            student = s
            break

    if student is None:
        print("Student not found!")
        return

    print(f"\n--- Grade Report for {student['name']} ---")

    # filter results for student
    personal_results = [r for r in results if r["student_id"] == student_id]

    if not personal_results:
        print("No results for this student.")
        return

    total_points = 0
    total_credits = 0

    for r in personal_results:
        course = None
        for c in courses:
            if c["id"] == r["course_id"]:
                course = c
                break

        gp = grade_points[r["grade"]]
        credit = course["credit"]

        total_points += gp * credit
        total_credits += credit

        print(f"{course['id']} - {course['name']} | Grade: {r['grade']} | Credit: {credit}")

    gpa = total_points / total_credits
    print(f"\nTotal Credits: {total_credits}")
    print(f"GPA: {gpa:.2f}")