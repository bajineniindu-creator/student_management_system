
students = []

def add_student():
    print("\n--- Add Student ---")

    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")
    marks = input("Enter Student Marks: ")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "marks": marks
    }

    students.append(student)

    print("\nStudent added successfully!")


print("================================")
print("    STUDENT MANAGEMENT SYSTEM")
print("================================")

print("1. Add Student")
print("2. View Students")
print("3. Search Student")
print("4. Update Student")
print("5. Delete Student")
print("6. Exit")

choice = input("Enter your choice: ")

if choice == "1":
    add_student()
else:
    print("Feature coming soon!")

print("======Add Student======")
print("Student_ID:", student_id)
print("Enter name:", name)
print("Enter age:", age)
print("Enter marks:", marks)
print("Student added successfully!")      