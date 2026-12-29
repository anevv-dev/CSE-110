child_price = float(input("What is the price of a child's meal? "))
adult_price = float(input("What is the price of an adult's meal? "))
children = int(input("How many children are there? "))
adults = int(input("How many adults are there? "))

subtotal = child_price * children + adult_price * adults
print(f"\nSubtotal: ${subtotal:.2f}")

tax_rate = float(input("\nWhat is the sales tax rate? "))
sales_tax = subtotal * tax_rate / 100
total = subtotal + sales_tax
print(f"Sales Tax: ${sales_tax:.2f}")
print(f"Total: ${total:.2f}")

payment = float(input("\nWhat is the payment amount? "))
change = payment - total
print(f"Change: ${change:.2f}")
