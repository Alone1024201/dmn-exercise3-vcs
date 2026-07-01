import random

print("Who are you?")
user_name = input("> ")
print(f"Hello, {user_name}!")

print("Tossing a coin...")

round1 = random.choice(['Heads', 'Tails'])
round2 = random.choice(['Heads', 'Tails'])
round3 = random.choice(['Heads', 'Tails'])

print(f"Round 1: {round1}")
print(f"Round 2: {round2}")
print(f"Round 3: {round3}")

results = [round1, round2, round3]
heads_count = results.count('Heads')
tails_count = results.count('Tails')

print(f"Heads: {heads_count}, Tails: {tails_count}")