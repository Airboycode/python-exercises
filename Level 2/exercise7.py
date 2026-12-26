password = "Python"
count = 0

while True:
    pword = input("Enter your password: ")
    count += 1
    if pword == password and count <= 3:
            print("Password Successful")
            break
    elif pword != password and count < 3:
            print("Try again!")
    else:
         print("You are locked out!")
         break
