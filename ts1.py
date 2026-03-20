#!/bin/python3

class VendingMachine:
    def __init__(self, num_items, item_price):
        self.num_items = num_items
        self.item_price = item_price

    def buy(self, req_items, money):
        price = req_items * self.item_price
        print("price", price, "req_items", req_items, "num_items", self.num_items, money)
        items = self.num_items - req_items
        if items >= 0 and money >= price:
            self.num_items -= req_items
            return money - price

        if req_items > self.num_items:
            print("not enough items: ", self.num_items, req_items)
            raise ValueError("Not enough items in the machine")

        if self.num_items >= req_items and price > money:
            raise ValueError("Not enough coins")

        return money

obj = VendingMachine(10, 2)
print(obj.buy(1, 5))
