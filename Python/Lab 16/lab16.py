def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b

def modulus(a, b):
    if b == 0:
        return None
    return a % b

def power(base, exp=2):
    return base ** exp

def format_number(n):
    if n == int(n):
        return int(n)
    return n

history = []

f = open("history.txt", "a")
f.close()

f = open("history.txt", "r")
for line in f:
    if line.strip() != "":
        history.append(line.strip())
f.close()

print("==========================================")
print("  ENTERPRISE MODULAR UTILITY CALCULATOR")
print("==========================================")

while True:
    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus / Remainder (%)")
    print("6. Power / Exponentiation (Default: Square)")
    print("7. View Calculation History")
    print("8. Exit")

    ch = input("\nEnter your choice (1-8): ")
    record = ""

    if ch in ["1", "2", "3", "4", "5"]:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if ch == "1":
            res = add(a, b)
            record = str(format_number(a)) + " + " + str(format_number(b)) + " = " + str(format_number(res))
            print("[RESULT]", record)

        elif ch == "2":
            res = subtract(a, b)
            record = str(format_number(a)) + " - " + str(format_number(b)) + " = " + str(format_number(res))
            print("[RESULT]", record)

        elif ch == "3":
            res = multiply(a, b)
            record = str(format_number(a)) + " * " + str(format_number(b)) + " = " + str(format_number(res))
            print("[RESULT]", record)

        elif ch == "4":
            res = divide(a, b)
            if res == None:
                print("[ERROR] Cannot divide by zero.")
            else:
                record = str(format_number(a)) + " / " + str(format_number(b)) + " = " + str(format_number(res))
                print("[RESULT]", record)

        elif ch == "5":
            res = modulus(a, b)
            if res == None:
                print("[ERROR] Cannot find modulus by zero.")
            else:
                record = str(format_number(a)) + " % " + str(format_number(b)) + " = " + str(format_number(res))
                print("[RESULT]", record)

    elif ch == "6":
        base = float(input("Enter base number: "))
        exp = input("Enter exponent (press Enter for default 2): ")
        if exp == "":
            res = power(base)
            record = str(format_number(base)) + " ^ 2 = " + str(format_number(res))
        else:
            e = float(exp)
            res = power(base, e)
            record = str(format_number(base)) + " ^ " + str(format_number(e)) + " = " + str(format_number(res))
        print("[RESULT]", record)

    elif ch == "7":
        print("\n--- Calculation History ---")
        if len(history) == 0:
            print("No calculations yet.")
        else:
            for i in range(len(history)):
                print(str(i + 1) + ". " + history[i])

    elif ch == "8":
        print("\nThank you for using Utility Calculator. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please enter 1 to 8.")

    if record != "":
        history.append(record)
        f = open("history.txt", "a")
        f.write(record + "\n")
        f.close()