inventory={
    "Laptop":35,
    "Mouse":90,
    "Keyboard":50
    }
item=input("Enter Item:")
if item in inventory:
    print("Stock=",inventory[item])
else:
    print("Item Not Available")

