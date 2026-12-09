def write_notes(filename, content):
    f = open(filename, "w")
    f.write(content)
    f.close()
    print("[SUCCESS] Notes successfully saved to '" + filename + "'.")

def read_notes(filename):
    f = open(filename, "r")
    data = f.read()
    f.close()
    return data

f = open("notes.txt", "a")
f.close()

print("==========================================")
print("      STUDENT NOTES MANAGEMENT SYSTEM")
print("==========================================")

while True:
    print("\nSelect an operation:")
    print("1. Write / Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")

    ch = input("\nEnter choice (1-3): ")

    if ch == "1":
        text = input("Enter notes to save: ")
        write_notes("notes.txt", text)

    elif ch == "2":
        content = read_notes("notes.txt")
        print("\n--- Saved Notes (notes.txt) ---")
        if content == "":
            print("No notes saved yet.")
        else:
            print(content)

    elif ch == "3":
        print("\nThank you for using the Notes Management System. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 3.")