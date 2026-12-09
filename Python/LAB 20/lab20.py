def append_entry(filename, entry):
    f = open(filename, "a")
    f.write(entry + "\n")
    f.close()
    print("[SUCCESS] New entry logged to '" + filename + "'.")

def display_log(filename):
    f = open(filename, "r")
    lines = []
    for line in f:
        if line.strip() != "":
            lines.append(line.strip())
    f.close()

    print("\n------------- DAILY LOG BOOK -------------")
    for i in range(len(lines)):
        num = i + 1
        if num < 10:
            tag = "[0" + str(num) + "]"
        else:
            tag = "[" + str(num) + "]"
        print(tag, lines[i])
    print("------------------------------------------")
    print("Total Logged Entries:", len(lines))
    print("==========================================")

f = open("daily_log.txt", "a")
f.close()

f = open("daily_log.txt", "r")
existing = f.read().strip()
f.close()

if existing == "":
    f = open("daily_log.txt", "w")
    f.write("09:00 AM - System server startup verified.\n")
    f.write("10:30 AM - Morning attendance synchronized.\n")
    f.close()

print("==========================================")
print("          OFFICE DAILY LOG BOOK")
print("==========================================")

while True:
    print("\nSelect an operation:")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    ch = input("\nEnter choice (1-3): ")

    if ch == "1":
        entry = input("Enter log entry: ")
        if entry != "":
            append_entry("daily_log.txt", entry)
        else:
            print("[ERROR] Log entry cannot be empty.")

    elif ch == "2":
        display_log("daily_log.txt")

    elif ch == "3":
        print("\nThank you for using the Daily Log Book. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 3.")