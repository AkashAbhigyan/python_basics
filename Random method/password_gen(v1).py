import random
import string

lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
symbols = string.punctuation
numbers = string.digits

random_lowercase = random.choices(lowercase)
random_uppercase = random.choices(uppercase)
random_symbol = random.choices(symbols)
random_digit = random.choices(numbers)

char = lowercase + uppercase + symbols + numbers
password_char = ""

length = int(input("Enter the length of the password:"))

for pas in range(length):
    password_char += random.choice(char)
print(f"Generated password: {password_char}")







