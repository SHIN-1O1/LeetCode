class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count, canidate = 0, 0
        for num in nums:
            if num == canidate:
                count += 1
            elif count == 0:
                canidate = num
            else:
                count -= 1
        return canidate
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna