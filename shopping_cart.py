#shopping cart program
#Added Creativity:
#1. Added Quantity support for each item.
#2. Improved formatting so items align neatly in columns.

print("Welcome to the Shopping Cart Program!")

item_names = []
item_prices = []
item_quantities = []

while True:
    print("Please select one of the following:")
    print("1. Add item")
    print("2. View cart")
    print("3. Remove Item")
    print("4. Compute total")
    print("5. Quit")

    choice = input("Please enter an action: ")

    if choice == "1":
        name = input("What item would you like to add? ")
        price = float(input(f"What is the price of '{name}'? "))
        quantity = int(input(f"How many '{name}' would you like to add? "))

        item_names.append(name)
        item_prices.append(price)
        item_quantities.append(quantity)

        print(f"{name} has been added to the cart.\n ")

    elif choice == "2":
        if len(item_names) == 0:
            print("your cart is empty.\n")
        else:
            print("the content of the shopping cart are: ")

            for i in range(len(item_names)):
                print(f"{i+1}. {item_names[i]:10} - ${item_prices[i]} (Qty: {item_quantities[i]})")

            print()

    elif choice == "3":
        if len(item_names) == 0:
            print("Your cart is empty. Nothing to remove.\n")
        else:
            number = int(input("Which item number would you like to remove? "))
            if 1 <= number <= len(item_names):
                removed = item_names.pop(number - 1)
                item_prices.pop(number - 1)
                item_quantities.pop(number - 1)
                print(f"{removed} has been removed.\n")
            else:
                print("That item number is not in the cart.\n")

    elif choice == "4":
        total = 0
        for i in range(len(item_prices)):
            total += item_prices[i] * item_quantities[i]

        print(f"The total price of the item in the shopping cart is ${total:.2f}\n")

    elif choice == "5":
        print("Thank you, Goodbye!")
        break

    else:
        print("Invalid input. Please choose a number from 1-5.\n")
