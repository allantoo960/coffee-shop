from customer import Customer
from coffee import Coffee

alice = Customer("Alice")
bob = Customer("Bob")

latte = Coffee("Latte")
espresso = Coffee("Espresso")

alice.create_order(latte, 4.5)
alice.create_order(espresso, 5.0)
bob.create_order(latte, 6.0)

print(alice.coffees())        # [Coffee(Latte), Coffee(Espresso)]
print(latte.customers())      # [Customer(Alice), Customer(Bob)]
print(latte.num_orders())     # 2
print(latte.average_price())  # 5.25
print(Customer.most_aficionado(latte).name)  # Bob

