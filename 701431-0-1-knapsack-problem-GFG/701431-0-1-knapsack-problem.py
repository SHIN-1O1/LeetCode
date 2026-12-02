class Solution:
    def knapsack(self, W: int, val: list[int], wt: list[int]) -> int:
        n = len(wt)
        dp = [[0] * (W + 1) for _ in range(n + 1)]

        for i in range(1, n + 1):
            for j in range(1, W + 1):
                dp[i][j] = dp[i - 1][j]

                if wt[i - 1] <= j:
                    take = val[i - 1] + dp[i - 1][j - wt[i - 1]]
                    dp[i][j] = max(dp[i][j], take)

        return dp[n][W]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna