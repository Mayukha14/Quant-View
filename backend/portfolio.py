class Portfolio:
    def __init__(self, cash=100000):
        self.cash = cash
        self.holdings = {}

    def buy(self, ticker, shares, price):
        cost = shares * price

        if cost <= self.cash:
            self.cash -= cost

            if ticker not in self.holdings:
                self.holdings[ticker] = 0

            self.holdings[ticker] += shares

    def sell(self, ticker, shares, price):
        if ticker in self.holdings:
            if self.holdings[ticker] >= shares:
                self.holdings[ticker] -= shares
                self.cash += shares * price

    def show(self):
        print("Cash:", self.cash)
        print("Holdings:", self.holdings)