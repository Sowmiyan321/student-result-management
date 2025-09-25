import csv

students = []  # List to hold all student records

# Load data from CSV file at startup
def load_from_file():
    try:
        with open("students.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                students.append({
                    "name": row["Name"],
                    "roll_no": row["Roll No"],
                    "subjects": eval(row["Subjects"]),   # convert string dict back to Python dict
                    "total": int(row["Total"]),
                    "result": row["Result"]
                })
        print("📂 Data loaded from students.csv\n")
    except FileNotFoundError:
        print("⚠️ No previous records found. Starting fresh.\n")

# Save data to CSV file
def save_to_file():
    with open("students.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Roll No", "Subjects", "Total", "Result"])
        for s in students:
            writer.writerow([s["name"], s["roll_no"], s["subjects"], s["total"], s["result"]])
    print("✅ Data saved to students.csv\n")

# Add student record
def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    
    subjects = {}
    num_subjects = int(input("Enter number of subjects: "))
    
    for i in range(num_subjects):
        sub_name = input(f"Enter subject {i+1} name: ")
        mark = int(input(f"Enter marks for {sub_name}: "))
        subjects[sub_name] = mark
    
    total = sum(subjects.values())
    
    # Subject-level pass/fail
    subject_results = {}
    for sub, mark in subjects.items():
        subject_results[sub] = "Pass" if mark >= 50 else "Fail"
    
    # Overall result
    if all(mark >= 50 for mark in subjects.values()) and total >= 250:
        overall_result = "Pass"
    else:
        overall_result = "Fail"
    
    student = {
        "name": name,
        "roll_no": roll_no,
        "subjects": {sub: (mark, subject_results[sub]) for sub, mark in subjects.items()},
        "total": total,
        "result": overall_result
    }
    students.append(student)
    print("\n✅ Student record added successfully!\n")

def view_students():
    if not students:
        print("\n⚠️ No student records found!\n")
        return
    print("\n--- All Student Records ---")
    for idx, s in enumerate(students, start=1):
        print(f"\nStudent {idx}:")
        print(f" Name       : {s['name']}")
        print(f" Roll No    : {s['roll_no']}")
        print(" Subjects   :")
        for sub, (mark, res) in s["subjects"].items():
            print(f"   {sub}: {mark} ({res})")
        print(f" Total      : {s['total']}")
        print(f" Overall    : {s['result']}")
    print()

def search_student():
    roll_no = input("Enter roll number to search: ")
    for s in students:
        if s["roll_no"] == roll_no:
            print("\n--- Student Found ---")
            print(f" Name       : {s['name']}")
            print(f" Roll No    : {s['roll_no']}")
            print(" Subjects   :")
            for sub, (mark, res) in s["subjects"].items():
                print(f"   {sub}: {mark} ({res})")
            print(f" Total      : {s['total']}")
            print(f" Overall    : {s['result']}\n")
            return
    print("⚠️ Student not found!\n")

def delete_student():
    roll_no = input("Enter roll number to delete: ")
    for s in students:
        if s["roll_no"] == roll_no:
            students.remove(s)
            print("🗑️ Student record deleted successfully!\n")
            return
    print("⚠️ Student not found!\n")

# --------- Main Program ---------
load_from_file()  # Load previous data if available

while True:
    print("===== Student Result Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Save & Exit")
    
    choice = input("Enter your choice (1-5): ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        save_to_file()
        print("👋 Exiting... Goodbye!")
        break
    else:
        print("⚠️ Invalid choice! Please try again.\n")
