from students.studentsservice import add_student, list_students
from courses.coursesservice import add_course, list_courses
from results.resultsservice import add_result, list_results
from gradesreport.gradesreport import calculate_gpa

students = []
courses = []
results = []

def menu():
    print("\n===== GPA CALCULATOR SYSTEM =====")
    print("1. Students")
    print("2. Courses")
    print("3. Results")
    print("4. Grade Report")
    print("5. Exit")

while True:
    menu()
    choice = input("Enter choice: ")
    if choice == "1":
        print("\n1. List Students")
        print("2. Add Student")
        sub = input("Enter: ")

        if sub == "1":
            list_students(students)

        elif sub == "2":
            add_student(students)

    elif choice == "2":
        print("\n1. List Courses")
        print("2. Add Course")
        sub = input("Enter: ")

        if sub == "1":
            list_courses(courses)

        elif sub == "2":
            add_course(courses)
    elif choice == "3":
        print("\n1. List Results")
        print("2. Add Result")
        sub = input("Enter: ")

        if sub == "1":
            list_results(results)

        elif sub == "2":
            add_result(results, students, courses)


    elif choice == "4":
        student_id = input("Enter Student ID: ")
        calculate_gpa(student_id, results, students, courses)

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")