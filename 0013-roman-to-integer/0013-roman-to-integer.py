class Solution:
    def romanToInt(self, s: str) -> int:
            rom = {'I': 1,'V': 5,'X': 10,'L': 50,'C': 100,'D': 500,'M': 1000,}
            total = 0
            s = s.replace("IV", "IIII").replace("IX", "VIIII")
            s = s.replace("XL", "XXXX").replace("XC", "LXXXX")
            s = s.replace("CD", "CCCC").replace("CM", "DCCCC")

            for char in s:
                if char == 'I':
                    total += 1
                elif char == 'V':
                    total += 5
                elif char == 'X':
                    total += 10
                elif char == 'L':
                    total += 50
                elif char == 'C':
                    total += 100
                elif char == 'D':
                    total += 500
                elif char == 'M':
                    total += 1000
                else:
                    return -1
            return total


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna