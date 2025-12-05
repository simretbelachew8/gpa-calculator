def add_result(results, students, courses):
    print("\n--- Add Result ---")
    sid = input("Enter Student ID: ")
    cid = input("Enter Course ID: ")
    grade = input("Enter Grade (A, B, C, D, F): ").upper()

    # validate student
    if not any(s["id"] == sid for s in students):
        print("Student not found!")
        return

    # validate course
    if not any(c["id"] == cid for c in courses):
        print("Course not found!")
        return

    results.append({
        "student_id": sid,
        "course_id": cid,
        "grade": grade
    })

    print("Result added successfully!")


def list_results(results):
    print("\n--- All Results ---")
    if not results:
        print("No results yet.")
        return

    for r in results:
        print(f"Student: {r['student_id']} | Course: {r['course_id']} | Grade: {r['grade']}")