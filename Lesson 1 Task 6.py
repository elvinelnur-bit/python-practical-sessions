import random

num  = random.randint(1,10)

cehd_sayi =3

while cehd_sayi > 0:
    user_number = int(input("Please enter a number: "))
    if user_number > num:
        print("Your number is greater than the number")
        cehd_sayi = cehd_sayi - 1
    elif user_number < num:
        print("Your number is less than the number")
        cehd_sayi = cehd_sayi - 1
    else:
        print("SUCCESS!")
        
if cehd_sayi == 0:
    print("You have no more chances...")
    print(f"The mysterious number was  {num}")
