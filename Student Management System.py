# Student Management System

students = {}

# Function to add student
def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    
    try:
        marks = int(input("Enter Marks: "))
        students[roll] = {"name": name, "marks": marks}
        print("Student added successfully!")
    except ValueError:
        print("Invalid marks input! Please enter a number.")

# Function to display students
def display_students():
    if len(students) == 0:
        print("No student records found!")
    else:
        print("\n--- Student Records ---")
        for roll, data in students.items():
            print(f"Roll: {roll}")
            print(f"Name: {data['name']}")
            print(f"Marks: {data['marks']}")
            print("---------------------")

# Function to search student
def search_student():
    roll = input("Enter Roll Number to search: ")
    
    if roll in students:
        print("\nStudent Found:")
        print(f"Name: {students[roll]['name']}")
        print(f"Marks: {students[roll]['marks']}")
    else:
        print("Student not found!")

# Function to delete student
def delete_student():
    roll = input("Enter Roll Number to delete: ")
    
    if roll in students:
        del students[roll]
        print("Student deleted successfully!")
    else:
        print("Student not found!")

# Main program loop
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Exiting program... Thank you!")
        break
    else:
        print("Invalid choice! Please try again.")