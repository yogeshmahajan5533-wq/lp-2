# Problem Statement:
# Implement Greedy search algorithm using Coin Change problem.

coins = [1,2,5,10,20,50,100]

amount = 289

result = []

for coin in reversed(coins):

    while amount >= coin:
        amount -= coin
        result.append(coin)

print("Coins Used:", result)
