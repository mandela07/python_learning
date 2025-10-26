print("=== Shopping Bill ====")

item_name = input("Enter Item name: ")
item_price = float(input("Enter Item price: "))
item_quantity = int(input("Enter Item quantity: "))
item_tax = 0.18

subtotal = item_price * item_quantity
tax_amount = subtotal * item_tax
total = subtotal + tax_amount

print(f"\n ==== Recipt ===")
print(f"Item: {item_name}")
print(f"Price: ₹ {item_price:.2f}")
print(f"Quantity: {item_quantity}")
print(f"Subtotal: ₹ {subtotal:.2f}")
print(f"Tax (18%): ₹ {tax_amount:.2f}")
print((f"Total: ₹ {total:.2f}"))