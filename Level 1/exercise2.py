price = float(input("What is the price of the Mango? $"))
quantity = int(input("How many mangoes are you buying? "))
total = quantity * price
print(f"The price of {quantity} Mangoes is ${total:.2f}")