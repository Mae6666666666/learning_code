

def coffee():
    total_price = 0
    drink_count = 0
    while True:
        customer_name = input("Please give your name: ")
        if customer_name == "done":
            break
        drink = input("Please give your drink: ")
        if drink == "latte":
            total_price += 3.50
            drink_count += 1
        elif drink == "americano":
            total_price += 3.00
            drink_count += 1
        elif drink == "espresso":
            total_price += 2.50
            drink_count += 1
        else:
            print("Warning, this drink is not available")
    print(f"The total price is {total_price}, you ordered {drink_count} drinks.")

coffee()
