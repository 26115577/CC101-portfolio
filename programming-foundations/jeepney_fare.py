# File Name: jeepney_fare.py
# Name: Ariana Kate L. Balaoro
# Section: BSCS 1-1
# Date: November 13, 2026
# Purpose: Calculates jeepney fare with a possible student,
# senior citizen, or PWD discount.

distance = int(input("Enter distance in kilometers: "))
discount = input("Do you qualify for a discount? (Y/N): ")

fare = 13.00

if distance > 4:
    extra_km = distance - 4
    fare = fare + (extra_km * 1.80)

if discount.upper() == "Y":
    fare = fare * 0.80

print(f"Total fare: PHP {fare:.2f}")