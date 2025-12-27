import time

COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int) -> dict[int, int]:
    # We assume that COINS are sorted in descending order
    # We will store a coin as a key and its count as a value
    change: dict[int, int] = {}
    # For every coin type (largest to smallest)
    for coin in COINS:
        # Calculate how many of this coin we can use (greedy choice)
        if amount >= coin:
            # Store the count of how many coins of this type we can use
            change[coin] = amount // coin
            # Update remaining amount using modulo
            amount %= coin

    return change


def find_min_coins(amount: int) -> dict[int, int]:
    # Create a table to store minimum coins needed for each amount
    # dp[i] will store the minimum number of coins needed to make amount i.
    dp = [float('inf')] * (amount + 1)
    # 0 coins needed to make amount 0. Then to make amount 1 we need at least
    # one coint with value 1, for amount 2 we need at least one coin with value 2,
    # for amount 3 we need at least two coins with value 2 and 1, etc.
    dp[0] = 0

    # In parallel create a table to store which coin was used at each amount,
    # e.g. for amount 1 we used coin 1, for amount 2 we used coin 2,
    # for amount 3 we used coin 2, etc.
    coin_used = [-1] * (amount + 1)

    # For each amount from 1 to target amount
    for a in range(1, amount + 1):
        # Try each coin
        for coin in COINS:
            # If coin can be used (coin <= a) and using it results in fewer coins
            # than the current best solution (dp[a - coin] + 1 < dp[a])
            # e.g. for amount 5 and coin 5:
            # dp[5 - 5] + 1 = 0 + 1 = 1 < dp[5] (infinity)
            # So we can use coin 5 for amount 5
            # And for the next coin 2, while dp[5] is now 1:
            # dp[5 - 2] + 1 = 2 + 1 = 3 < dp[5] (1) - condition fails, so we skip coin 2
            if coin <= a and dp[a - coin] + 1 < dp[a]:
                # Update the minimum coins needed for amount a
                dp[a] = dp[a - coin] + 1
                # Store the last coin used to make amount a
                coin_used[a] = coin
            # Else continue to next coin, and keep the infinity value in dp[a]

    # We will store the keys as coin types and values as their counts
    result: dict[int, int] = {}
    # Start from the target amount and work backwards
    current = amount
    while current > 0:
        # Get the coin that was used for the current amount
        coin = coin_used[current]
        if coin not in result:
            result[coin] = 0
        # Increment the count for this coin
        result[coin] += 1
        # Subtract the coin's value from the current amount
        current -= coin

    return result


AMOUNT = 113

print(f"Making change for amount: {AMOUNT}\n")

# Test greedy approach with timing
start = time.time()
greedy_coins = find_coins_greedy(AMOUNT)
greedy_time = time.time() - start

print("Greedy approach result:")
print(greedy_coins)
print(f"Number of coins: {sum(greedy_coins.values())}")
print(
    f"The sum of each coin type: {sum(coin * count for coin, count in greedy_coins.items())}"
)
print(f"Execution time: {greedy_time:.10f} seconds")

# Test DP approach with timing
start = time.time()
dp_coins = find_min_coins(AMOUNT)
dp_time = time.time() - start

print("\nDynamic programming approach result:")
print(dp_coins)
print(f"Number of coins: {sum(dp_coins.values())}")
print(
    f"The sum of each coin type: {sum(coin * count for coin, count in dp_coins.items())}"
)
print(f"Execution time: {dp_time:.10f} seconds")
