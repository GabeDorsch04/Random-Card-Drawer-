import random

# 1. Build the deck (same as before)
suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
deck = []

for suit in suits:
    for rank in ranks:
        deck.append(rank + " of " + suit)

# 2. Define the different ways Python can randomly pick a card
def use_choice():
    card = random.choice(deck)
    return card, "random.choice()"

def use_sample():
    # sample() grabs a specific number of items. We want 1.
    card = random.sample(deck, 1)[0]
    return card, "random.sample()"

def use_randint():
    # randint() picks a random number. We use it to find a card's numbered position (0 to 51).
    random_index = random.randint(0, len(deck) - 1)
    card = deck[random_index]
    return card, "random.randint()"

def use_randrange():
    # randrange() is very similar to randint, just another way to get a random number.
    random_index = random.randrange(len(deck))
    card = deck[random_index]
    return card, "random.randrange()"

# 3. Put our functions into an array!
list_of_random_functions = [use_choice, use_sample, use_randint, use_randrange]

# 4. Randomly pick one of the functions from the array
selected_function = random.choice(list_of_random_functions)

# 5. Execute the function we picked!
drawn_card, method_used = selected_function()

# 6. Show the results
print("-----------------------------")
print("Python randomly selected this method to use: " + method_used)
print("You drew the: " + drawn_card)
print("-----------------------------")