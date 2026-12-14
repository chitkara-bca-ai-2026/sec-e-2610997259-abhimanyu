f = open("data.txt", "a")
f.close()

f = open("data.txt", "r")
check = f.read().strip()
f.close()

if check == "":
    f = open("data.txt", "w")
    f.write("BOOK|Python Crash Course|Eric Matthes|2019|Programming\n")
    f.write("BOOK|Automate the Boring Stuff|Al Sweigart|2020|Programming\n")
    f.write("BOOK|Artificial Intelligence: A Modern Approach|Stuart Russell|2021|AI\n")
    f.write("BOOK|Clean Code|Robert C. Martin|2008|Software Engineering\n")
    f.write("WISH|AI\n")
    f.write("WISH|Cloud Computing\n")
    f.write("WISH|Robotics\n")
    f.write("WISH|Cybersecurity\n")
    f.close()

books = []
library_categories = set()
student_wishlist = set()

f = open("data.txt", "r")
for line in f:
    line = line.strip()
    if line != "":
        parts = line.split("|")
        if parts[0] == "BOOK":
            book_tuple = (parts[1], parts[2], parts[3], parts[4])
            books.append(book_tuple)
            library_categories.add(parts[4])
        elif parts[0] == "WISH":
            student_wishlist.add(parts[1])
f.close()

print("==================================================")
print("          LIBRARY BOOK & CATEGORY MANAGER")
print("==================================================")

while True:
    print("\nSelect an operation:")
    print("1. View Cataloged Books")
    print("2. Add New Book Record")
    print("3. View Unique Library Categories")
    print("4. Add Category to Student Wishlist")
    print("5. Run Category Gap Analysis")
    print("6. Exit")

    ch = input("\nEnter your choice (1-6): ")

    if ch == "1":
        print("\n--- Current Library Catalog (Fixed Records) ---")
        i = 1
        for book in books:
            title, author, year, category = book
            print(str(i) + '. "' + title + '" by ' + author + " (" + year + ") | Genre: " + category)
            i = i + 1
        print("Total Books:", len(books))

    elif ch == "2":
        print("\n--- Add New Book Record ---")
        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()
        year = input("Enter publication year: ").strip()
        category = input("Enter category/genre: ").strip()

        if title != "" and author != "" and year != "" and category != "":
            new_book = (title, author, year, category)
            books.append(new_book)
            library_categories.add(category)

            f = open("data.txt", "a")
            f.write("BOOK|" + title + "|" + author + "|" + year + "|" + category + "\n")
            f.close()

            print('\n[SUCCESS] "' + title + '" added as an immutable catalog record.')
            print('[INFO] Category set updated with: "' + category + '"')
        else:
            print("\n[ERROR] All fields are required.")

    elif ch == "3":
        print("\n--- Unique Categories Available in Library (Set) ---")
        for cat in sorted(library_categories):
            print("- " + cat)
        print("Total Unique Genres:", len(library_categories))

    elif ch == "4":
        print("\n--- Add to Student Wishlist ---")
        genre = input("Enter requested category: ").strip()
        if genre != "":
            if genre not in student_wishlist:
                f = open("data.txt", "a")
                f.write("WISH|" + genre + "\n")
                f.close()
            student_wishlist.add(genre)
            print('[SUCCESS] "' + genre + '" added to student wishlist.')
        else:
            print("[ERROR] Category cannot be empty.")

    elif ch == "5":
        print("\n============== CATEGORY GAP ANALYSIS ==============")
        print("Library Holdings (Set):", sorted(library_categories))
        print("Student Wishlist (Set):", sorted(student_wishlist))

        in_stock = library_categories & student_wishlist
        needed = student_wishlist - library_categories
        combined = library_categories | student_wishlist

        print("\n1. Already in Stock (Intersection &):")
        print("  ", sorted(in_stock))

        print("\n2. Purchase Order Needed (Difference -):")
        print("  ", sorted(needed))

        print("\n3. Full Combined Genre Coverage (Union |):")
        print("  ", sorted(combined))
        print("===================================================")

    elif ch == "6":
        print("\nThank you for using the Library Manager. Goodbye!")
        break

    else:
        print("\n[ERROR] Invalid choice! Please enter a number between 1 and 6.")