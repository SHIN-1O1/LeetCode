class Solution:
    def findPoisonedDuration(self, timeSeries: list[int], duration: int) -> int:
        total = 0
        n = len(timeSeries)
        if duration == 0:
            return 0

        for i in range(n-1):
            total += min(duration, timeSeries[i + 1] - timeSeries[i])
        return total + duration

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna