class Solution:
    def intToRoman(self, num: int) -> str: 
        rom = [(1000, "M"),(900, "CM"),(500, "D"),(400, "CD"),(100, "C"),
            (90, "XC"),(50, "L"),(40, "XL"),(10, "X"),(9, "IX"),(5, "V"),(4, "IV"),(1, "I")]

        total = []
        for val, sym in rom:
            if num == 0:
                break
            count, num = divmod(num, val)
            total.append(sym * count)

        return "".join(total)


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna