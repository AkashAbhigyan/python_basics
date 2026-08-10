import random
import string

lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
numbers = string.digits
symbols = string.punctuation

try:
    length = int(input("Password length: "))
except ValueError:
    print("Invalid input! Please enter a valid number.")
    exit()

include_uppercase = input("Include uppercase letters? (y/n): ").lower()
include_numbers = input("Include numbers? (y/n): ").lower()
include_symbols = input("Include symbols? (y/n): ").lower()
include_lowercase = input("Include lowercase letters? (y/n): ").lower()

characters = ""

if include_uppercase == "y":
    characters += uppercase

if include_numbers == "y":
    characters += numbers

if include_symbols == "y":
    characters += symbols

if include_lowercase == "y":
    characters += lowercase

if not characters:
    print("No character types selected! Please select at least one character type.")
    exit()

password = []

selected_types = sum([
    include_uppercase == "y",
    include_numbers == "y",
    include_symbols == "y",
    include_lowercase == "y"
])

if length < selected_types:
    print("Password length is too short for the selected character types!")
    exit()

for _ in range(length - selected_types):
    password.append(random.choice(characters))

if include_uppercase == "y":
    password.append(random.choice(uppercase))

if include_numbers == "y":
    password.append(random.choice(numbers))

if include_symbols == "y":
    password.append(random.choice(symbols))

if include_lowercase == "y":
    password.append(random.choice(lowercase))

random.shuffle(password)
print(f"Generated password: {''.join(password)}")

