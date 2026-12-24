# Dickson Cafe Ordering System
# Author: Dickson Channel Omar
# Business Process Automation Project

orders = []

while True:
    print("==========================")
    print(" WELCOME TO DICKSON CAFE")
    print("==========================")

    print("\nFOOD MENU")
    print("1. Chicken Rice - RM8.00")
    print("2. Fried Rice - RM7.00")
    print("3. Mee Goreng - RM6.50")
    print("4. Nasi Lemak - RM5.00")
    print("5. Chicken Burger - RM9.00")

    food_choice = int(input("\nChoose your food (1-5): "))
    quantity = int(input("Enter food quantity: "))

    if food_choice == 1:
        food_name = "Chicken Rice"
        food_price = 8.00
    elif food_choice == 2:
        food_name = "Fried Rice"
        food_price = 7.00
    elif food_choice == 3:
        food_name = "Mee Goreng"
        food_price = 6.50
    elif food_choice == 4:
        food_name = "Nasi Lemak"
        food_price = 5.00
    elif food_choice == 5:
        food_name = "Chicken Burger"
        food_price = 9.00
    else:
        print("Invalid food selection")
        continue

    print("\nDRINK MENU")
    print("1. Mineral Water - RM1.50")
    print("2. Teh Tarik - RM2.50")
    print("3. Milo Ice - RM3.50")
    print("4. Orange Juice - RM4.00")

    drink_choice = int(input("\nChoose your drink (1-4): "))
    drink_quantity = int(input("Enter drink quantity: "))

    if drink_choice == 1:
        drink_name = "Mineral Water"
        drink_price = 1.50
    elif drink_choice == 2:
        drink_name = "Teh Tarik"
        drink_price = 2.50
    elif drink_choice == 3:
        drink_name = "Milo Ice"
        drink_price = 3.50
    elif drink_choice == 4:
        drink_name = "Orange Juice"
        drink_price = 4.00
    else:
        print("Invalid drink selection")
        continue

    if quantity <= 0 or drink_quantity <= 0:
        print("Quantity must be greater than zero")
        continue

    food_total = food_price * quantity
    drink_total = drink_price * drink_quantity

    orders.append({
        "food_name": food_name,
        "food_price": food_price,
        "food_quantity": quantity,
        "food_total": food_total,
        "drink_name": drink_name,
        "drink_price": drink_price,
        "drink_quantity": drink_quantity,
        "drink_total": drink_total
    })

    subtotal = food_total + drink_total

    print(f"Order added. Subtotal: RM{subtotal:.2f}")

    another = input(
        "\nAdd more items? (yes/no): "
    ).strip().lower()

    if another != "yes":
        break

# Receipt Generation

print("\n==========================")
print(" DICKSON CAFE RECEIPT")
print("==========================")

grand_total = 0

for order in orders:

    print("\n" + order["food_name"])
    print(f"Price: RM{order['food_price']:.2f}")
    print("Quantity:", order["food_quantity"])
    print(f"Food Total: RM{order['food_total']:.2f}")

    print("--------------------------")

    print(order["drink_name"])
    print(f"Price: RM{order['drink_price']:.2f}")
    print("Quantity:", order["drink_quantity"])
    print(f"Drink Total: RM{order['drink_total']:.2f}")

    order_total = order["food_total"] + order["drink_total"]
    grand_total += order_total

    print(f"Order Total: RM{order_total:.2f}")

print("==========================")
print(f"GRAND TOTAL: RM{grand_total:.2f}")
print("==========================")
print("THANK YOU! PLEASE COME AGAIN")
