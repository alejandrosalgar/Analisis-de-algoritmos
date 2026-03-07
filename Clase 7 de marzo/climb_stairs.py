# LeetCode 70 - Climbing Stairs
# Programación dinámica: dp[i] = formas de llegar al escalón i
# Recurrencia: dp[i] = dp[i-1] + dp[i-2]  (caso base dp[0]=1, dp[1]=1)


def climbStairs(n: int) -> int:
    """Solución con O(1) espacio: solo guardamos los dos valores anteriores."""
    if n <= 1:
        return 1
    prev2 = 1   # formas de llegar al escalón 0
    prev1 = 1   # formas de llegar al escalón 1
    for i in range(2, n + 1):
        actual = prev1 + prev2
        prev2, prev1 = prev1, actual
    return prev1


def climb_stairs_tab(n: int) -> int:
    """Solución con tabla completa (tabulación). Tiempo O(n), espacio O(n)."""
    if n <= 1:
        return 1
    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


if __name__ == "__main__":
    for n in [2, 3, 4, 5]:
        print(f"n={n} -> {climbStairs(n)} formas")
