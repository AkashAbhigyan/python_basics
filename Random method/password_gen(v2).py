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
inc_up = input("Include uppercase?(y/n): ")
inc_low = input("Include lowercase?(y/n): ")
inc_sym = input("Include symbol?(y/n): ")
inc_dig = input("Include numbers?(y/n): ")

if inc_up == "y":
    uppercase += string.ascii_uppercase