import requests

BASE_URL = "http://127.0.0.1:5000"


def view_inventory():
    res = requests.get(f"{BASE_URL}/inventory")
    print(res.json())


def view_product():
    product_id = input("Enter product ID: ")
    res = requests.get(f"{BASE_URL}/inventory/{product_id}")
    print(res.json())


def add_product():
    barcode = input("Enter barcode: ")
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))

    data = {
        "barcode": barcode,
        "price": price,
        "quantity": quantity
    }

    res = requests.post(f"{BASE_URL}/inventory", json=data)
    print(res.json())


def update_product():
    product_id = input("Enter product ID: ")
    price = input("New price (press enter to skip): ")
    quantity = input("New quantity (press enter to skip): ")

    data = {}

    if price:
        data["price"] = float(price)
    if quantity:
        data["quantity"] = int(quantity)

    res = requests.patch(f"{BASE_URL}/inventory/{product_id}", json=data)
    print(res.json())


def delete_product():
    product_id = input("Enter product ID: ")
    res = requests.delete(f"{BASE_URL}/inventory/{product_id}")
    print(res.json())


def lookup_product():
    barcode = input("Enter barcode: ")
    res = requests.get(f"{BASE_URL}/lookup/{barcode}")
    print(res.json())


def menu():
    while True:
        print("\n===== INVENTORY SYSTEM =====")
        print("1. View Inventory")
        print("2. View Product")
        print("3. Add Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Lookup Product (OpenFoodFacts)")
        print("7. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            view_inventory()
        elif choice == "2":
            view_product()
        elif choice == "3":
            add_product()
        elif choice == "4":
            update_product()
        elif choice == "5":
            delete_product()
        elif choice == "6":
            lookup_product()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    menu()