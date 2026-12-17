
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
                if len(data) == 7:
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
    if product == "Laptop":
        price = 250000 * quantity
    elif product == "Phone":
        price = 150000 * quantity
    elif product == "Headphones":
        price = 25000 * quantity
    elif product == "Keyboard":
        price = 18000 * quantity
    elif product == "Mouse":
        price = 8000 * quantity
    else:
        return 0
    if quantity >= 10:
        price *= 0.8
    elif quantity >= 5:
        price *= 0.9
    elif quantity >= 3:
        price *= 0.95
    return int(price)

def create_order(customer, product, quantity, order_list=[]):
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
        print("1. Create order  2. Show orders 3. Show products  4. Exit")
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
        elif choice == "3":
            for product, price in products.items():
                print(product, "-", price)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid menu option")

if __name__ == "__main__":
    main()