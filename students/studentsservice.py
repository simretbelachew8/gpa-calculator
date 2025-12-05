def add_student(students):
    print("\n--- Register New Student ---")
    sid = input("Student ID: ")
    name = input("Student Name: ")

    students.append({
        "id": sid,
        "name": name
    })

    print("Student registered successfully!")


def list_students(students):
    print("\n--- Student List ---")
    if not students:
        print("No students yet.")
        return

    for s in students:
        print(f"ID: {s['id']}, Name: {s['name']}")


def find_student(student_id, students):
    for s in students:
        if s["id"] == student_id:
            return s
    return None