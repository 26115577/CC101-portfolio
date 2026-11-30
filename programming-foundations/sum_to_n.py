# File Name: sum_to_n.py
# Name: Ariana Kate L. Balaoro
# Section: BSCS 1-1
# Date: November 13, 2026
# Purpose: The program asks for a positive whole number n and uses a for loop with range() to compute 1 + 2 + ... + n.

n = int(input("Enter a positive whole number: "))

total = 0

for number in range(1, n + 1):
    total = total + number

print(f"The sum is: {total}")

