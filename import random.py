import random

print("Welcome User")

user =int (input("Type a number from 1 to 10"))

computer=random.randint(1, 11)

if user == computer:
    print("correct!")
else:
    print("try again")