itemID = 1000

def calculate_total_value(price,quantity):
    return price*quantity

def add_inventory_id():
    global itemID
    itemID += 1
    itemName= input("Enter the name of item: ")
    quantity=int(input("Enter the quantity: "))
    price= int(input("Enter the price of item: $"))
    totalPrice=calculate_total_value(price,quantity)
    return totalPrice,itemName,quantity,price

totalPrice, itemName, quantity, price = add_inventory_id()


print(f"Item :{itemName}")
print(f"Item Id: {itemID}")
print(f"Quanitity: {quantity}")
print(f"Price: ${price}")
print(f"Total Price: ${totalPrice}")