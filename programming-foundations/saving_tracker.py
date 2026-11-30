# File Name: savings_tracker.py
# Name: Ariana Kate L. Balaoro
# Section: BSCS 1-1
# Date: November 13, 2026
# Purpose: The program keeps asking for the amount saved each day until the user enters 0. Then it displays the number of days and the total saved, with comma separators and two decimal places.

total = 0
days = 0

amount = float(input("Enter amount saved (0 to stop): "))

while amount != 0:
    total = total + amount
    days = days + 1

    amount = float(input("Enter amount saved (0 to stop): "))

print(f"Number of days: {days}")
print(f"Total savings: PHP {total:,.2f}")
