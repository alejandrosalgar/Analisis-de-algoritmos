# LeetCode 322 - Coin Change
# DP: dp[a] = mínimo número de monedas para formar la cantidad a
# Recurrencia: dp[a] = 1 + min{ dp[a - c] } para cada moneda c con c <= a


def coinChange(coins: list[int], amount: int) -> int:
    """Solución con tabulación. Tiempo O(amount * len(coins)), espacio O(amount)."""
    if amount == 0:
        return 0
    INF = amount + 1
    dp = [INF] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], 1 + dp[a - c])
    return dp[amount] if dp[amount] != INF else -1


def coin_change_memo(coins: list[int], amount: int) -> int:
    """Solución con memoización (top-down)."""
    memo = {}

    def rec(a: int) -> int:
        if a == 0:
            return 0
        if a in memo:
            return memo[a]
        best = amount + 1
        for c in coins:
            if c <= a:
                best = min(best, 1 + rec(a - c))
        memo[a] = best
        return memo[a]

    ans = rec(amount)
    return ans if ans <= amount else -1


if __name__ == "__main__":
    print(coinChange([1, 2, 5], 11))   # 3
    print(coinChange([2], 3))           # -1
    print(coinChange([1], 0))          # 0
