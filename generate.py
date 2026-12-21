import random

# coin = random.choice(["heads", "tails"]) #to print random btw heads or tails
# print(coin)

# number = random.randint(1, 10) # to print random numbers from 1 to 10
# print(number)


# to shuffle and print using random.shuffle
cards = ["jack","queen", "king"] 
random.shuffle(cards)
for card in cards:
    print(card)
