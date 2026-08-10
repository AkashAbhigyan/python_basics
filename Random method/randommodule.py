import random
a = random.randint(1, 10)
b = random.randrange(1, 10)
c = random.uniform(1, 10)
d = random.choice(["A", "B", "C"])
e = random.choices(["A", "B", "C"], k=2)

print(f"Random integer between 1 and 10: {a}")
print(f"Random number from range 1 to 10: {b}")
print(f"Random float between 1 and 10: {c}")
print(f"Random choice from list: {d}")
print(f"Random choices from list: {e}")

p1 = random.randrange(1, 100)
print(f"Random number from range 1 to 100: {p1}")

p2 = random.choice(["Rock", "Paper", "Scissors"])
print(f"Random choice from list: {p2}")

p3 = random.sample(["A", "B", "C", "D", "E", "F", "G", "H"], 8)
team1 = p3[:4]
team2 = p3[4:8]
print(f"Team 1: {team1}")
print(f"Team 2: {team2}")


