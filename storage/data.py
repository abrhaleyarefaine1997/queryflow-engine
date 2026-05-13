#storage/data.py
customers = [
    {"customer_id": 1, "name": "Alice", "city": "London", "age": 25},
    {"customer_id": 2, "name": "Bob", "city": "Paris", "age": 30},
    {"customer_id": 3, "name": "Charlie", "city": "Berlin", "age": 35},
    {"customer_id": 4, "name": "David", "city": "London", "age": 40},
    {"customer_id": 5, "name": "Eve", "city": "Paris", "age": 28},
    {"customer_id": 6, "name": "Frank", "city": "Berlin", "age": 33},
]

orders = [
    {"order_id": 101, "customer_id": 1, "amount": 250, "product": "Laptop"},
    {"order_id": 102, "customer_id": 2, "amount": 80, "product": "Mouse"},
    {"order_id": 103, "customer_id": 1, "amount": 120, "product": "Keyboard"},
    {"order_id": 104, "customer_id": 3, "amount": 500, "product": "Monitor"},
    {"order_id": 105, "customer_id": 4, "amount": 60, "product": "USB Cable"},
    {"order_id": 106, "customer_id": 5, "amount": 700, "product": "Laptop"},
]

products = [
    {"product": "Laptop", "category": "Electronics", "price": 1000},
    {"product": "Mouse", "category": "Electronics", "price": 20},
    {"product": "Keyboard", "category": "Electronics", "price": 50},
    {"product": "Monitor", "category": "Electronics", "price": 300},
    {"product": "USB Cable", "category": "Accessories", "price": 10},
]