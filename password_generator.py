import random
import string

#function to generate a password containing letters, numbers, symbols
#combined together
#to be returned
def password_gen(length=8):
    letters = string.ascii_letters #a-zA-Z
    numbers = string.digits #123456789
    symbols = string.punctuation #@!?#$...
    all_chars = letters + numbers + symbols
    password = ""
    for i in range(length):
        password += random.choice(all_chars)
    return password


#function to save the password inside the password.txt file
def save_password(password):
    with open("password.txt", 'w') as f:
        f.write(password)

try:
    password_length = int(input("How long Password? "))
    password = password_gen(password_length)
    save_password(password)
except ValueError:
    print("Your input is not valid.")


