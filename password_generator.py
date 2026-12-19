import string
import random
length = int(input("Enter the length of the password: "))
characters= string.ascii_letters + string.digits+ string.punctuation
if length <3:
    print("Password length must be at least 3.")
else:
    password=""
    for i in range(length):
        password += random.choice(characters)
    print("Your Password is: ", password)

