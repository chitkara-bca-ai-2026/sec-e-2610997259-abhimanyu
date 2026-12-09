def get_document_statistics(filename):
    f = open(filename, "r")
    text = f.read()
    f.close()

    f = open(filename, "r")
    lines = f.readlines()
    f.close()

    line_count = len(lines)
    word_count = len(text.split())
    char_count = len(text)
    return (line_count, word_count, char_count)

def display_document(filename):
    f = open(filename, "r")
    lines = f.readlines()
    f.close()

    print("\n--- Document Preview (" + filename + ") ---")
    for i in range(len(lines)):
        print(str(i + 1) + " | " + lines[i].strip())

f = open("document.txt", "a")
f.close()

f = open("document.txt", "r")
check = f.read().strip()
f.close()

if check == "":
    f = open("document.txt", "w")
    f.write("Artificial Intelligence is transforming modern industries.\n")
    f.write("Python provides powerful libraries for text processing and data analysis.\n")
    f.write("Developers use file handling to store and retrieve persistent records.\n")
    f.write("Modular programming ensures code is clean, reusable, and easy to maintain.\n")
    f.close()

print("==========================================")
print("      DOCUMENT STATISTICS ANALYZER")
print("==========================================")

while True:
    print("\nSelect an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")

    ch = input("\nEnter choice (1-3): ")

    if ch == "1":
        lines, words, chars = get_document_statistics("document.txt")
        print("\n------------- DOCUMENT REPORT -------------")
        print("Target File      : document.txt")
        print("Total Lines      :", lines)
        print("Total Words      :", words)
        print("Total Characters :", chars)
        print("------------------------------------------")

    elif ch == "2":
        display_document("document.txt")

    elif ch == "3":
        print("\nThank you for using Document Statistics Analyzer. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 3.")