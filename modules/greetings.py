print(__name__)
def greet(name, time_of_day):
    if time_of_day.lower() == "morning":
        print(f"Good morning, {name}!")
    elif time_of_day.lower() == "afternoon":
        print(f"Good afternoon, {name}!")
    elif time_of_day.lower() == "evening":
        print(f"Good evening, {name}!")
    else:
        print(f"Hello, {name}!")

if __name__ == "__main__":
    print("Greetings module initialized.")
        