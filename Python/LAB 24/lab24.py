import csv

def read_all_students(filename):
    f = open(filename, "r")
    reader = csv.DictReader(f)
    print("\n------------- ALL ENROLLED STUDENTS -------------")
    print("Roll No".ljust(10) + "Name".ljust(14) + "Subject".ljust(13) + "Marks")
    print("-------------------------------------------------")
    count = 0
    for row in reader:
        count = count + 1
        print(row["RollNo"].ljust(10) + row["Name"].ljust(14) + row["Subject"].ljust(13) + row["Marks"])
    f.close()
    print("-------------------------------------------------")
    print("Total Records:", count)

def filter_students_above_threshold(filename, threshold=50):
    f = open(filename, "r")
    reader = csv.DictReader(f)
    print("\n------------- STUDENTS WITH MARKS > " + str(threshold) + " -------------")
    print("Roll No".ljust(10) + "Name".ljust(14) + "Subject".ljust(13) + "Marks")
    print("----------------------------------------------------")
    count = 0
    for row in reader:
        if int(row["Marks"]) > threshold:
            count = count + 1
            print(row["RollNo"].ljust(10) + row["Name"].ljust(14) + row["Subject"].ljust(13) + row["Marks"])
    f.close()
    print("----------------------------------------------------")
    print("Qualified Students Count:", count)

f = open("students_data.csv", "a")
f.close()

f = open("students_data.csv", "r")
check = f.read().strip()
f.close()

if check == "":
    f = open("students_data.csv", "w")
    f.write("RollNo,Name,Subject,Marks\n")
    f.write("101,Aman,Python,85\n")
    f.write("102,Riya,Python,92\n")
    f.write("103,Karan,Python,45\n")
    f.write("104,Neha,Python,78\n")
    f.write("105,Mohit,Python,38\n")
    f.write("106,Pooja,Python,91\n")
    f.close()

print("==========================================")
print("      STUDENT RESULT ANALYSIS SYSTEM")
print("==========================================")

while True:
    print("\nSelect an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")

    ch = input("\nEnter choice (1-3): ")

    if ch == "1":
        read_all_students("students_data.csv")

    elif ch == "2":
        filter_students_above_threshold("students_data.csv")

    elif ch == "3":
        print("\nThank you for using Student Result Analysis System. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 3.")