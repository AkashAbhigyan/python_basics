import random
import string

lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
numbers = string.digits
symbols = string.punctuation

length = int(input("Password length: "))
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

password = ""

for _ in range(length):
    password += random.choice(characters)

print(f"Generated password: {password}")
