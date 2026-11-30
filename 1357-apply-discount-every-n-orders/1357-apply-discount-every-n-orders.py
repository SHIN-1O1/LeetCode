class Cashier:
    def __init__(self, n, discount, products, prices):

        self.n = n
        self.discount = discount
        self.count = 0
        self.price_map = {}

        for i in range(len(products)):
            self.price_map[products[i]] = prices[i]

    def getBill(self, product, amount):

        bill = 0

        for i in range(len(product)):
            price = self.price_map[product[i]]
            bill += price * amount[i]

        self.count += 1

        if self.count % self.n == 0:
            bill = bill * (100 - self.discount) / 100

        return float(bill)


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna