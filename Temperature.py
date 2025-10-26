print("=== Temperature Converter ===")

celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius *9/5) +32
kelvin = celsius + 273.15

print(f"\n {celsius}°C is equal to:")
print(f"{fahrenheit:.2f}°F")
print(f"{kelvin:.2f}K")