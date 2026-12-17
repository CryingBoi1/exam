
import os
import random
from datetime import datetime

orders = []
products = {"Laptop": 250000, "Phone": 150000, "Headphones": 25000, "Keyboard": 18000, "Mouse": 8000}
statuses = ["New", "Processing", "Shipped", "Delivered", "Cancelled"]

def load_orders():
    global orders
    if os.path.exists("orders.txt"):
        try:
            file = open("orders.txt", "r")
            for line in file:
                data = line.strip().split("|")
                datalenvalue = 7
                if len(data) == datalenvalue:
                    orders.append({"id": int(data[0]), "customer": data[1], "product": data[2],
                                   "quantity": int(data[3]), "total": int(data[4]), "status": data[5], "date": data[6]})
            file.close()
        except:
            print("Error loading orders")

def save_orders():
    file = open("orders.txt", "w")
    for order in orders:
        file.write(f"{order['id']}|{order['customer']}|{order['product']}|{order['quantity']}|{order['total']}|{order['status']}|{order['date']}\n")
    file.close()

def calculate_price(product, quantity):
    price = product * quantity
    discount = 1
    discountquantity20percent = 10
    discountquantity10percent = 5
    discountquantity5percent = 3
    if quantity >= discountquantity20percent:
        discount = 0.8
        price *= discount
    elif quantity >= discountquantity10percent:
        discount = 0.9
        price *= discount
    elif quantity >= discountquantity5percent:
        discount = 0.95
        price *= discount
    return int(price)

def create_order(customer, product, quantity):
    if customer == "" or product not in products or quantity <= 0:
        print("Invalid order data")
        return
    total = calculate_price(product, quantity)
    order = {"id": random.randint(1000, 9999), "customer": customer, "product": product,
             "quantity": quantity, "total": total, "status": "New", "date": datetime.now().strftime("%Y-%m-%d %H:%M")}
    orders.append(order)
    save_orders()
    print("Order created:", order["id"], "Total:", total)

def show_orders():
    if not orders:
        print("No orders found")
        return
    for order in orders:
        print("-------------------------------")
        print("ID:", order["id"], "Customer:", order["customer"])
        print("Product:", order["product"], "Quantity:", order["quantity"])
        print("Total:", order["total"], "Status:", order["status"])
        print("Date:", order["date"])

def main():
    load_orders()
    while True:
        print("\n========== ORDER SERVICE ==========")
        print("1.Create order, 2.Show orders, Anything else: Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            customer = input("Customer name: ")
            for product, price in products.items():
                print(product, "-", price)
            product = input("Enter product name: ")
            try:
                quantity = int(input("Enter quantity: "))
            except:
                print("Invalid quantity")
                continue
            create_order(customer, product, quantity, orders)
        elif choice == "2":
            show_orders()
        else:
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()