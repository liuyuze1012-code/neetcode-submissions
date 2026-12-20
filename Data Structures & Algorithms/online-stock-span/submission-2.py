class StockSpanner:

    def __init__(self):
        self.stack = []
        
    def next(self, price: int) -> int:
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack[-1][1]
            self.stack.pop()
        self.stack.append((price, span))
        return span

        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)


# stack = [(price1, span1), (price2, span2), (price3, span3), (price4, span4), (price5, span5)]
# stack[-1][0] <= price
# if yes, then we pop, pair = (price3, span3)
# span += 