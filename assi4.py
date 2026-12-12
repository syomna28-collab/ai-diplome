orders = [
    {
        "id": 101,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "Mouse", "quantity": 2, "price": 250}
        ]
    },
    {
        "id": 102,
        "customer": "Sara",
        "city": "Cairo",
        "items": [
            {"name": "Headphones", "quantity": 1, "price": 900}
        ]
    },
    {
        "id": 103,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "USB Cable", "quantity": 3, "price": 100}
        ]
    },
    {
        "id": 104,
        "customer": "Omar",
        "city": "Giza",
        "items": [
            {"name": "Mouse", "quantity": 1, "price": 250},
            {"name": "Monitor", "quantity": 1, "price": 3500}
        ]
    },
    {
        "id": 105,
        "customer": "Mona",
        "city": "Cairo",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "USB Cable", "quantity": 2, "price": 100}
        ]
    }
]
unique_customers=set()
for order in orders:
    unique_customers.add(order["customer"])
print("unique customers:",unique_customers)
print("number of customers:",len(unique_customers))
unique_cities=set()
for order in orders:
    unique_cities.add(order["city"])
print("unique cities:",unique_cities)
print("number of cities:",len(unique_cities))
unique_products=set()
for order in orders:
    for item in order["items"]:
        unique_products.add(item["name"])
print("unique products:",unique_products)
print("number of products:",len(unique_products))

order_summary =[]
for order in orders:
    order_summary.append((order["id"],order["customer"],order["city"]))    

for id, customer, city in order_summary:
    print(id, "-", customer, "-", city)

order_prices={}
for order in orders :
    total=0
    for item in order["items"]:
        total+=item["quantity"]*item["price"]
    order_prices[order["id"]]=total
print("order prices:",order_prices)
total_rev=0
for price in order_prices.values():
    total_rev+=price
print(total_rev)
customer_spending={}
for order in orders:
    customer=order["customer"]
    price = order_prices[order["id"]]
    customer_spending[customer] = customer_spending.get(customer, 0) + price
print(customer_spending)

expensive_orders = [
    order_id
    for order_id, price in order_prices.items()
    if price > 1000
]
print("expensive orders:",expensive_orders)
ranking=sorted(customer_spending.items(),key=lambda x:x[1],reverse=True )
for rank, (customer, spending) in enumerate(ranking, start=1):
    print(rank, customer, spending)
    
    
    


