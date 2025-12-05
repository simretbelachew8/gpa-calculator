def add_course(courses):
    print("\n--- Register New Course ---")
    cid = input("Course ID: ")
    name = input("Course Name: ")
    credit = float(input("Credit Hour: "))

    courses.append({
        "id": cid,
        "name": name,
        "credit": credit
    })

    print("Course added successfully!")


def list_courses(courses):
    print("\n--- Course List ---")
    if not courses:
        print("No courses yet.")
        return

    for c in courses:
        print(f"ID: {c['id']}  |  {c['name']}  |  Credit: {c['credit']}")


def find_course(course_id, courses):
    for c in courses:
        if c["id"] == course_id:
            return c
    return None