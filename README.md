##  Project Overview

This is a Python-based domain modeling project for a Coffee Shop using Object-Oriented Programming (OOP). The project models the relationships between customers, coffees, and their orders using classes and basic data validation.

### Key Entities:
- `Customer`
- `Coffee`
- `Order`

## 🧱 Folder Structure

coffee_shop/
├── customer.py # Defines the Customer class
├── coffee.py # Defines the Coffee class
├── order.py # Defines the Order class
├── debug.py # Script to test functionality manually
├── Pipfile # Pipenv environment setup file
├── Pipfile.lock # Pipenv lock file
└── README.md # This file

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Pipenv installed globally

### Setup Instructions

1. Clone the repository and navigate to the folder:
    ```bash
    git clone <your_repo_url>
    cd coffee_shop
    ```

2. Install dependencies and activate the virtual environment:
    ```bash
    pipenv install
    pipenv shell
    ```

3. Run the `debug.py` file to interactively test your classes:
    ```bash
    python debug.py
    ```

## 🧠 Domain Logic Summary

### `Customer`
- Has a name (1–15 characters)
- Can place many orders
- Can retrieve all coffees ordered and total spending
- Can return the most frequent customer for a given coffee

### `Coffee`
- Has a name (min 3 characters)
- Can be associated with many customers and orders
- Can calculate average price

### `Order`
- Bridges `Customer` and `Coffee` with a price (1.0–10.0)
- Used to manage and trace orders

## 💡 Example Usage

```python
john = Customer("John")
latte = Coffee("Latte")
order1 = Order(john, latte, 3.5)

print(john.coffees())      
print(latte.customers())   
