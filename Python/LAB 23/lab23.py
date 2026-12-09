def store_student(filename, name, marks):
    f = open(filename, "a")
    f.write(name + "," + str(marks) + "\n")
    f.close()
    print("[SUCCESS] Record for '" + name + "' (" + str(marks) + " marks) stored successfully.")

def display_and_calculate_average(filename):
    f = open(filename, "r")
    names = []
    marks_list = []
    for line in f:
        line = line.strip()
        if line != "":
            parts = line.split(",")
            names.append(parts[0])
            marks_list.append(int(parts[1]))
    f.close()

    print("\n------------- STUDENT MARKS LEDGER -------------")
    print("No.   Student Name       Marks Obtained")
    print("------------------------------------------------")
    for i in range(len(names)):
        print(str(i + 1).ljust(6) + names[i].ljust(19) + str(marks_list[i]))
    print("------------------------------------------------")

    if len(marks_list) > 0:
        total_marks = sum(marks_list)
        average = total_marks / len(marks_list)
        print("Total Students :", len(marks_list))
        print("Total Marks    :", total_marks)
        print("Class Average  :", "{:.2f}".format(average))
    else:
        print("No student records found.")
    print("================================================")

f = open("student_marks.txt", "a")
f.close()

f = open("student_marks.txt", "r")
check = f.read().strip()
f.close()

if check == "":
    f = open("student_marks.txt", "w")
    f.write("Aman,85\n")
    f.write("Riya,92\n")
    f.write("Karan,78\n")
    f.close()

print("==========================================")
print("     STUDENT MARKS FILE HANDLING TOOL")
print("==========================================")

while True:
    print("\nSelect an operation:")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")

    ch = input("\nEnter choice (1-3): ")

    if ch == "1":
        display_and_calculate_average("student_marks.txt")

    elif ch == "2":
        name = input("Enter Student Name: ")
        marks = int(input("Enter Marks (0-100): "))
        if name != "" and marks >= 0 and marks <= 100:
            store_student("student_marks.txt", name, marks)
        else:
            print("[ERROR] Invalid name or marks (must be between 0 and 100).")

    elif ch == "3":
        print("\nThank you for using Student Marks Tool. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 3.")