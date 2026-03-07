# LeetCode 53 - Maximum Subarray (Kadane)
# DP: dp[i] = suma máxima de un subarreglo que termina en la posición i
# Recurrencia: dp[i] = max(dp[i-1] + nums[i], nums[i])


def maxSubArray(nums: list[int]) -> int:
    """Solución Kadane con O(1) espacio. Tiempo O(n)."""
    if not nums:
        return 0
    cur = nums[0]
    best = nums[0]
    for i in range(1, len(nums)):
        cur = max(cur + nums[i], nums[i])
        best = max(best, cur)
    return best


def max_subarray_tab(nums: list[int]) -> int:
    """Solución con tabla. Tiempo O(n), espacio O(n)."""
    if not nums:
        return 0
    n = len(nums)
    dp = [0] * n
    dp[0] = nums[0]
    for i in range(1, n):
        dp[i] = max(dp[i - 1] + nums[i], nums[i])
    return max(dp)


if __name__ == "__main__":
    ej = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print(f"nums = {ej}")
    print(f"Max subarray sum = {maxSubArray(ej)}")  # 6
