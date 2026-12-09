students = {}

f = open("students.txt", "r")
for line in f:
    line = line.strip()
    if line != "":
        parts = line.split("|")
        roll = parts[0]
        marks_str = parts[4].split(",")
        marks = []
        for m in marks_str:
            marks.append(int(m))
        students[roll] = {
            "Name": parts[1],
            "Branch": parts[2],
            "Semester": parts[3],
            "Marks": marks
        }
f.close()

print("==================================================")
print("       STUDENT INFORMATION MANAGEMENT SYSTEM")
print("==================================================")

while True:
    print("\nSelect an operation:")
    print("1. View All Students")
    print("2. Search Student by Roll Number")
    print("3. Register New Student")
    print("4. Update Student Details")
    print("5. View Academic Performance")
    print("6. Delete Student Record")
    print("7. Exit")

    ch = input("\nEnter your choice (1-7): ")

    if ch == "1":
        print("\n--- Enrolled Student Records ---")
        for roll, data in students.items():
            print("Roll No:", roll, "| Name:", data["Name"], "| Branch:", data["Branch"])
            print("| Sem:", data["Semester"], "| Marks:", data["Marks"])
        print("Total Enrolled Students:", len(students))

    elif ch == "2":
        roll = input("Enter Roll Number to search: ")
        data = students.get(roll)
        if data != None:
            print("\n[FOUND] Record for Roll No " + roll + ":")
            print("Name     :", data["Name"])
            print("Branch   :", data["Branch"])
            print("Semester :", data["Semester"])
            print("Marks    :", data["Marks"])
        else:
            print("\n[ERROR] Student with Roll No " + roll + " not found.")

    elif ch == "3":
        print("\n--- Register New Student ---")
        roll = input("Enter Roll Number: ")
        if roll in students:
            print("\n[ERROR] Roll Number " + roll + " already exists.")
        else:
            name = input("Enter Student Name: ")
            branch = input("Enter Branch (e.g. BCA AI): ")
            sem = input("Enter Semester: ")
            print("Enter marks obtained in 3 subjects:")
            m1 = int(input("Subject 1: "))
            m2 = int(input("Subject 2: "))
            m3 = int(input("Subject 3: "))

            students[roll] = {
                "Name": name,
                "Branch": branch,
                "Semester": sem,
                "Marks": [m1, m2, m3]
            }

            f = open("students.txt", "a")
            f.write(roll + "|" + name + "|" + branch + "|" + sem + "|" + str(m1) + "," + str(m2) + "," + str(m3) + "\n")
            f.close()

            print("\n[SUCCESS] Student '" + name + "' (Roll No: " + roll + ") registered successfully.")

    elif ch == "4":
        roll = input("Enter Roll Number to update: ")
        if roll in students:
            print("Current details for " + students[roll]["Name"] + " (Roll " + roll + "):")
            print("1. Branch:", students[roll]["Branch"], "| 2. Semester:", students[roll]["Semester"])
            field = input("Choose field to update (1 for Branch, 2 for Semester): ")

            if field == "1":
                new_branch = input("Enter new branch: ")
                students[roll]["Branch"] = new_branch
                print("[SUCCESS] Branch updated to '" + new_branch + "'.")
            elif field == "2":
                new_sem = input("Enter new semester: ")
                students[roll]["Semester"] = new_sem
                print("[SUCCESS] Semester updated to '" + new_sem + "'.")
            else:
                print("[ERROR] Invalid field choice.")

            f = open("students.txt", "w")
            for r, d in students.items():
                m_list = d["Marks"]
                m_text = str(m_list[0]) + "," + str(m_list[1]) + "," + str(m_list[2])
                f.write(r + "|" + d["Name"] + "|" + d["Branch"] + "|" + d["Semester"] + "|" + m_text + "\n")
            f.close()
        else:
            print("\n[ERROR] Student not found.")

    elif ch == "5":
        roll = input("Enter Roll Number for Academic Performance: ")
        student = students.get(roll)
        if