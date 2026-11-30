class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.interval = n
        self.percent_to_pay = 100 - discount
        self.prices = dict(zip(products, prices))
        self.customers = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customers += 1
        subtotal = sum(self.prices[item] * quantity for item, quantity in zip(product, amount))
        if self.customers % self.interval == 0:
            return subtotal * self.percent_to_pay / 100
        return float(subtotal)
