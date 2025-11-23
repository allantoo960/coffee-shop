# customer.py
import coffee


class Customer:
    all = []

    def __init__(self, name: str):
        self.name = name
        Customer.all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Customer name must be a string.")
        if not (1 <= len(value) <= 15):
            raise ValueError("Customer name must be between 1 and 15 characters.")
        self._name = value

    def orders(self):
        from order import Order
        return [order for order in Order.all if order.customer == self]

    def coffees(self):
        return list({order.coffee for order in self.orders()})

    def create_order(self, coffee: "coffee", price: float):
        from order import Order
        return Order(self, coffee, price)

    @classmethod
    def most_aficionado(cls, coffee: "coffee"):
        from order import Order
        customers = {}
        for order in Order.all:
            if order.coffee == coffee:
                customers[order.customer] = customers.get(order.customer, 0) + order.price
        if not customers:
            return None
        return max(customers, key=customers.get)

    def __repr__(self):
        return f"Customer({self.name})"


