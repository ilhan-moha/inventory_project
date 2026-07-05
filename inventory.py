# inventory.py

inventory = [
    {
        "id": 1,
        "barcode": "737628064502",
        "name": "Organic Almond Milk",
        "brand": "Silk",
        "ingredients": "Filtered water, almonds, cane sugar",
        "price": 4.99,
        "quantity": 20
    },
    {
        "id": 2,
        "barcode": "3017620422003",
        "name": "Nutella",
        "brand": "Ferrero",
        "ingredients": "Sugar, Palm Oil, Hazelnuts",
        "price": 6.99,
        "quantity": 15
    }
]


def get_all_products():
    """Return all inventory items."""
    return inventory


def get_product(product_id):
    """Return a single product by ID."""
    for product in inventory:
        if product["id"] == product_id:
            return product
    return None


def add_product(product):
    """Add a new product to inventory."""
    inventory.append(product)
    return product


def update_product(product_id, updates):
    """Update an existing product."""
    product = get_product(product_id)

    if product:
        product.update(updates)
        return product

    return None


def delete_product(product_id):
    """Delete a product by ID."""
    product = get_product(product_id)

    if product:
        inventory.remove(product)
        return True

    return False


def next_id():
    """Generate the next available ID."""
    if not inventory:
        return 1

    return max(item["id"] for item in inventory) + 1