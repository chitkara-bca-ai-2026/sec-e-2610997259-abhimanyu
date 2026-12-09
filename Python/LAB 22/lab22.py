def search_keyword(filename, keyword):
    f = open(filename, "r")
    print("\n--- Search Results for '" + keyword + "' ---")
    total = 0
    line_num = 0
    for line in f:
        line_num = line_num + 1
        clean_line = line.strip()
        count = clean_line.lower().count(keyword.lower())
        if count > 0:
            total = total + count
            if count == 1:
                word_label = "match"
            else:
                word_label = "matches"
            print("Line", line_num, "(" + str(count), word_label + "):", clean_line)
    f.close()

    if total == 0:
        print("No matching lines found.")
    print("\n[FOUND] Total occurrences of '" + keyword + "':", total)

def display_document(filename):
    f = open(filename, "r")
    print("\n--- Full Report Document (" + filename + ") ---")
    line_num = 0
    for line in f:
        line_num = line_num + 1
        print(str(line_num) + " | " + line.strip())
    f.close()

f = open("report.txt", "a")
f.close()

f = open("report.txt", "r")
check = f.read().strip()
f.close()

if check == "":
    f = open("report.txt", "w")
    f.write("Annual Technology and AI Progress Report.\n")
    f.write("The adoption of Artificial Intelligence accelerated across business units.\n")
    f.write("AI algorithms improved diagnostic accuracy in healthcare operations.\n")
    f.write("Data engineering pipelines were upgraded to support real-time data streaming.\n")
    f.write("The company plans further investments in AI research and machine learning.\n")
    f.close()

print("==========================================")
print("          KEYWORD SEARCH UTILITY")
print("==========================================")

while True:
    print("\nSelect an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")

    ch = input("\nEnter choice (1-3): ")

    if ch == "1":
        kw = input("Enter keyword to search: ")
        if kw != "":
            search_keyword("report.txt", kw)
        else:
            print("[ERROR] Keyword cannot be empty.")

    elif ch == "2":
        display_document("report.txt")

    elif ch == "3":
        print("\nThank you for using Keyword Search Utility. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 3.")