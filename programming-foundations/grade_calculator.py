#grade_calculator
lab = float(input("Enter your lab grade: "))
lecture = float(input("Enter your lecture grade: "))
rating = lab * 0.65 + lecture * 0.35
print(f"Midterm rating: {rating:.2f}")
