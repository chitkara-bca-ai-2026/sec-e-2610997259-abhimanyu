f = open("inventory.txt", "r")
items = []
for line in f:
    items.append(line.strip())
f.close()

print("========================================")
print("        INVENTORY CONTROL SYSTEM")
print("========================================")

while True:
    print("\nSelect an operation:")
    print("1. View Inventory")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. Sort Inventory")
    print("5. Exit")

    ch = input("\nEnter your choice (1-5): ")

    if ch == "1":
        print("\n--- Current Inventory ---")
        for i in range(len(items)):
            print(str(i + 1) + ". " + items[i])

    elif ch == "2":
        name = input("Enter item name to add: ")
        items.append(name)

        f = open("inventory.txt", "w")
        for x in items:
            f.write(x + "\n")
        f.close()

        print('[SUCCESS] "' + name + '" added to inventory.')

    elif ch == "3":
        name = input("Enter item name to remove: ")
        if name in items:
            items.remove(name)

            f = open("inventory.txt", "w")
            for x in items:
                f.write(x + "\n")
            f.close()

            print('[SUCCESS] "' + name + '" removed from inventory.')
        else:
            print('[ERROR] "' + name + '" not found in inventory.')

    elif ch == "4":
        items.sort()

        f = open("inventory.txt", "w")
        for x in items:
            f.write(x + "\n")
        f.close()

        print("\n[SUCCESS] Inventory sorted alphabetically.")
        print("Updated Inventory:")
        for i in range(len(items)):
            print(str(i + 1) + ". " + items[i])

    elif ch == "5":
        print("\nExiting Inventory Control System. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 5.")