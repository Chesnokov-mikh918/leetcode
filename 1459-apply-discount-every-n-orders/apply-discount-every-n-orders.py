class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.customers_past = 0
        self.n = n
        self.discount = discount
        self.prod_price = dict()
        for i in range(len(products)):
            self.prod_price[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        bill = 0
        self.customers_past += 1
        for i in range(len(product)):
            if self.customers_past % self.n == 0:
                bill += (amount[i] * self.prod_price[product[i]]) * ((100  - self.discount) / 100)
            else:
                bill += (amount[i] * self.prod_price[product[i]])
        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)