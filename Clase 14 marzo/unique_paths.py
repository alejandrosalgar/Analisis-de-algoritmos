# LeetCode 62 - Unique Paths
# DP 2D: dp[i][j] = número de caminos desde (0,0) hasta (i,j)
# Recurrencia: dp[i][j] = dp[i-1][j] + dp[i][j-1]; primera fila y columna = 1


def uniquePaths(m: int, n: int) -> int:
    """Solución con tabla completa. Tiempo O(m*n), espacio O(m*n)."""
    dp = [[0] * n for _ in range(m)]
    dp[0][0] = 1
    for j in range(1, n):
        dp[0][j] = 1
    for i in range(1, m):
        dp[i][0] = 1
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
    return dp[m - 1][n - 1]


def uniquePaths_opt(m: int, n: int) -> int:
    """Solución con una sola fila. Espacio O(n)."""
    row = [1] * n
    for i in range(1, m):
        for j in range(1, n):
            row[j] = row[j] + row[j - 1]
    return row[n - 1]


if __name__ == "__main__":
    print(uniquePaths(3, 7))   # 28
    print(uniquePaths(1, 1))   # 1
    print(uniquePaths_opt(3, 7))  # 28
