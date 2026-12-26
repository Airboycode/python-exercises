cart = int(input("Enter cart total: "))
isMember = input ("Are you a member(yes or no)? ").lower()== "yes"

if cart <= 0:
    print("Delivery fee applies")
elif cart > 50 or isMember:
    print("Free delivery")
else:
    print("Delivery fee applies")