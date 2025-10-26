print("=== Age Calculator ===")

birth_year = int(input("Enter your birth year: "))
current_year = 2025

age = current_year - birth_year
age_in_months = age * 12
age_in_days = age * 365

print(f"\nYour age in: ")
print(f"Years: {age}")
print(f"Months: {age_in_months}")
print(f"Days : {age_in_days}")

