
orders = []

print("----- COLLEGE CANTEEN -----")

print("Burger")
print("Sandwich")
print("Coffee")
print("Dosa")
print("French Fries")

# String number conversion
numbers = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5
}

n = input("\nHow many items do you want to order? ")

if n.lower() in numbers:
    n = numbers[n.lower()]

    for i in range(n):
        item = input("Enter item name: ")
        orders.append(item)

    print("\n----- YOUR ORDERS -----")
    print("All orders:", orders)

    if len(orders) > 0:
        finished = orders.pop(0)

        print("\nCompleted order:", finished)
        print("Pending orders:", orders)

    else:
        print("No orders available.")

else:
    print("Please enter a number in words.")

print("\nThank you for visiting our canteen!")
