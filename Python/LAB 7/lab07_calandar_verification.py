print("========================================")
print("      CALENDAR VERIFICATION SYSTEM")
print("========================================")

year = int(input("Enter year: "))

if year <= 0:
    print("\nError: Please enter a positive year greater than 0.")
else:
    if year % 100 == 0:
        if year % 400 == 0:
            status = "LEAP YEAR"
            days = 366
            feb = 29
            reason = "Century year divisible by 400"
        else:
            status = "COMMON YEAR"
            days = 365
            feb = 28
            reason = "Century year not divisible by 400"
    else:
        if year % 4 == 0:
            status = "LEAP YEAR"
            days = 366
            feb = 29
            reason = "Divisible by 4 and not a century year"
        else:
            status = "COMMON YEAR"
            days = 365
            feb = 28
            reason = "Not divisible by 4"

    print("\n----------------------------------------")
    print("Year:", year)
    print("Status:", status)
    print("Days in Year:", days, "days")
    print("Days in February:", feb, "days")
    print("Reason:", reason)
    print("----------------------------------------")