print("=== Personal Information ===")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")
is_student = input("Are you a sutdent? (Yes/No): ").lower() == "yes"

print("\n=== Your Information ===")
print(f"Name: {name}")
print(f"Age : {age}")
print(f"city : {city}")
print(f"student status: {'Yes' if is_student else 'No'}")
print(f"Birth Year : {2025 - age}")
