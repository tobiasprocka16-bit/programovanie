prices = [10, 5, 8, 3, 12]


print(min(prices))

prices_sorted = []

for i in range(0, len(prices)):
    current_min = 100000
    for j in range(0, len(prices)):
        if prices[j] < current_min:
            current_min = prices[j]
    prices.remove(current_min)
    prices_sorted.append(current_min)


print(prices_sorted)

#bubble sort je toto
