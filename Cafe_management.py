# Define menu of the restaurant
menu = {
    'Maggi': 40,
    'Pasta': 50,
    'Burger': 60,
    'Pizza': 90, 
    'Coffee':80,
    'Coldrink':35
}

#Greet customer first
print("Welcome to PYTHON Cafe!")
print("Menu- \nMaggi: Rs.40 \nPasta: Rs.50 \nBurger: Rs.60 \nPizza: Rs.90 \nDrinks - \nCoffee: Rs.80 \nColdrink: Rs.35")

#taken order_total variable to 0 price/value
order_total = 0

item_1 = input("Please enter your oder = ")
item_1qty = int(input("Enter Qty = "))

if item_1 in menu:
    order_total += menu[item_1] * item_1qty # 0 + 50 
    print(f"Your item {item_1} has been added to your order")
    # here f if formatted string allowed us to add variables using {} while printing
else:
    print(f"Sorry!! Ordered item {item_1} is not available yet!") # when enter unliste order in menu

# if costomer wants to oder something else
another_order = input("Do you want to add another item? (Yes/No) ")
if another_order == "Yes":
    item_2 = input("Please enter your second order = ")
    item_2qty = int(input("Enter Qty = "))

    if item_2 in menu:
        order_total += menu[item_2] * item_2qty
    else:
        print(f"Sorry!! Ordered item {item_2} is not available yet!")  
print(f"The total order \n{item_1} :{item_1qty} Qty. \n{item_2} :{item_2qty} Qty \nAnd Total amount to pay is Rs.{order_total}/- \nThank you!! Visit again...")




