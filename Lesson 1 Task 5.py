password = "secret123"

while True:
    user_input = input("Please enter your password: ")
    if user_input == password:
        print("Success!")
        break
    else:
        print("Wrong password")