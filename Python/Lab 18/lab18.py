def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

f = open("math_results.txt", "a")
f.close()

print("==========================================")
print("       MATHEMATICS LEARNING TOOL")
print("==========================================")

while True:
    print("\nSelect an operation:")
    print("1. Calculate Factorial")
    print("2. Generate Fibonacci Series")
    print("3. Exit")

    ch = input("\nEnter choice (1-3): ")

    if ch == "1":
        n = int(input("Enter a non-negative integer: "))
        if n < 0:
            print("[ERROR] Please enter a non-negative integer.")
        else:
            ans = factorial(n)
            res = "Factorial of " + str(n) + " (" + str(n) + "!) = " + str(ans)
            print("[RESULT]", res)

            f = open("math_results.txt", "a")
            f.write(res + "\n")
            f.close()

    elif ch == "2":
        terms = int(input("Enter number of terms to generate: "))
        if terms <= 0:
            print("[ERROR] Please enter a positive number of terms.")
        else:
            series = []
            for i in range(terms):
                series.append(fibonacci(i))
            res = "Fibonacci series (" + str(terms) + " terms): " + str(series)
            print("[RESULT]", res)

            f = open("math_results.txt", "a")
            f.write(res + "\n")
            f.close()

    elif ch == "3":
        print("\nThank you for using the Mathematics Learning Tool. Goodbye!")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 3.")