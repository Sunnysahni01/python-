#Define the menu of restaurant
menu = {
    'pizza':40,
    'pasta':50,
    'burger':60,
    'coffee':70,
    'spring roll':80,
    'ice cream':60,
    'cheese burger':80,
    'sub sandwic':100,
}

#greet
print("welcome to sonu restaurant")
print("pizza: Rs40\npasta: Rs50\nburger: Rs60\ncoffee: Rs70\nsprinhg roll: 80\nice cream: 60\ncheese burger: 80\nsub sandwich: 100\n")

order_total = 0
#80+70 = 150

item_1 = input("Enter the name of item you want to order = ")
if item_1 in menu:
    order_total += menu [item_1] #0+50
    print(f"your item {item_1} has been added to your order")

else:
    print(f"ordered item {item_1} is not avaialable yet!")

another_order = input("Doyou want to add another item? (yes/no) ")
if another_order =="yes":
    item_2 + input("enter the name of secound item = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"item {item_2} has beeen added to order")
    else:
        print(f"ordered item {item_2} is not avaialable!")

print(f"the total amount of item to pay is {order_total}")
        
    
    
