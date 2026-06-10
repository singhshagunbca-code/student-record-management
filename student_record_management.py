# ============================================
# Student Record Management System
# Author: Shagun Singh
# Description: A CLI app to manage student data
# ============================================

students = []

def add_student():
    print("\n--- Add New Student ---")
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")
    marks = input("Enter Marks: ")

    student = {
        "roll": roll,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks
    }
    students.append(student)
    print(f"\n✅ Student '{name}' added successfully!")

def view_students():
    print("\n--- All Students ---")
    if len(students) == 0:
        print("No students found.")
    else:
        for i, s in enumerate(students, 1):
            print(f"\nStudent {i}:")
            print(f"  Roll No : {s['roll']}")
            print(f"  Name    : {s['name']}")
            print(f"  Age     : {s['age']}")
            print(f"  Course  : {s['course']}")
            print(f"  Marks   : {s['marks']}")

def search_student():
    print("\n--- Search Student ---")
    name = input("Enter student name to search: ").lower()
    found = False
    for s in students:
        if name in s['name'].lower():
            print(f"\n✅ Found:")
            print(f"  Roll No : {s['roll']}")
            print(f"  Name    : {s['name']}")
            print(f"  Age     : {s['age']}")
            print(f"  Course  : {s['course']}")
            print(f"  Marks   : {s['marks']}")
            found = True
    if not found:
        print("❌ No student found with that name.")

def delete_student():
    print("\n--- Delete Student ---")
    roll = input("Enter Roll Number to delete: ")
    for s in students:
        if s['roll'] == roll:
            students.remove(s)
            print(f"✅ Student with Roll No '{roll}' deleted successfully!")
            return
    print("❌ No student found with that Roll Number.")

def update_student():
    print("\n--- Update Student ---")
    roll = input("Enter Roll Number to update: ")
    for s in students:
        if s['roll'] == roll:
            print("Leave blank to keep existing value.")
            name = input(f"New Name ({s['name']}): ")
            age = input(f"New Age ({s['age']}): ")
            course = input(f"New Course ({s['course']}): ")
            marks = input(f"New Marks ({s['marks']}): ")
            if name: s['name'] = name
            if age: s['age'] = age
            if course: s['course'] = course
            if marks: s['marks'] = marks
            print("✅ Student updated successfully!")
            return
    print("❌ No student found with that Roll Number.")

def main():
    print("=" * 40)
    print("  Student Record Management System")
    print("        Developed by Shagun Singh")
    print("=" * 40)

    while True:
        print("\n--- MAIN MENU ---")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            print("\nThank you for using Student Record Management System!")
            break
        else:
            print("❌ Invalid choice. Please enter 1-6.")

if __name__ == "__main__":
    main()