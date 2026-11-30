class Solution:
    def check(self, nums: list[int]) -> bool:
        n = len(nums)
        d = 0

        for i in range(n-1):
            if(nums[i] > nums[i+1]):
                d += 1
        if(nums[0] < nums[n-1]):
            d += 1
        if(d == 0 or d == 1):
            return True
        else:
            return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna