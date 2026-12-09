def calculate_results(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average

def display_student(roll, student):
    total, average = calculate_results(student["Marks"])
    print("Roll No:", roll, "| Name:", student["Name"], "| Marks:", student["Marks"], "| Total:", total, "| Average:", str(round(average, 2)) + "%")

def add_student(records, roll, name, marks):
    if roll in records:
        print("[ERROR] Roll Number '" + roll + "' already exists.")
    else:
        records[roll] = {
            "Name": name,
            "Marks": marks
        }
        f = open("records.txt", "a")
        f.write(roll + "|" + name + "|" + str(marks[0]) + "," + str(marks[1]) + "," + str(marks[2]) + "\n")
        f.close()
        print("[SUCCESS] Student '" + name + "' (Roll No: " + roll + ") added successfully.")

students = {}

f = open("records.txt", "a")
f.close()

f = open("records.txt", "r")
for line in f:
    line = line.strip()
    if line != "":
        parts = line.split("|")
        roll = parts[0]
        m_str = parts[2].split(",")
        marks = []
        for m in m_str:
            marks.append(int(m))
        students[roll] = {
            "Name": parts[1],
            "Marks": marks
        }
f.close()

if len(students) == 0:
    students = {
        "101": {"Name": "Aman", "Marks": [85, 90, 78]},
        "102": {"Name": "Riya", "Marks": [92, 88, 95]},
        "103": {"Name": "Karan", "Marks": [74, 80, 82]}
    }
    f = open("records.txt", "w")
    f.write("101|Aman|85,90,78\n")
    f.write("102|Riya|92,88,95\n")
    f.write("103|Karan|74,80,82\n")
    f.close()

print("==========================================")
print("    STUDENT RECORDS MANAGEMENT SYSTEM")
print("==========================================")

while True:
    print("\nSelect an operation:")
    print("1. Display All Students")
    print("2. Add New Student")
    print("3. Search Student")
    print("4. Exit")

    ch = input("\nEnter choice (1-4): ")

    if ch == "1":
        print("\n--- All Student Records ---")
        for roll, st in students.items():
            display_student(roll, st)
        print("Total Students:", len(students))

    elif ch == "2":
        print("\n--- Add New Student ---")
        roll = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")
        print("Enter marks for 3 subjects:")
        m1 = int(input("Subject 1: "))
        m2 = int(input("Subject 2: "))
        m3 = int(input("Subject 3: "))
        add_student(students, roll, name, [m1, m2, m3])

    elif ch == "3":
        roll = input("Enter Roll Number to search: ")
        st = students.get(roll)
        if st != None:
            print("[RECORD FOUND]")
            display_student(roll, st)
        else:
            print("[ERROR] No student found with Roll Number '" + roll + "'.")

    elif ch == "4":
        print("\nThank you for using the Student Records System. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 4.")