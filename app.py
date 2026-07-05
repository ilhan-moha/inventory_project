from flask import Flask, request, jsonify
from inventory import (
    inventory,
    get_all_products,
    get_product,
    add_product,
    update_product,
    delete_product,
    next_id
)
from openfoodfacts import fetch_product_from_api

app = Flask(__name__)

# -------------------------
# GET all inventory
# -------------------------
@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(get_all_products()), 200


# -------------------------
# GET single product
# -------------------------
@app.route("/inventory/<int:product_id>", methods=["GET"])
def get_single_product(product_id):
    product = get_product(product_id)

    if product:
        return jsonify(product), 200

    return jsonify({"error": "Product not found"}), 404


# -------------------------
# POST new product
# -------------------------
@app.route("/inventory", methods=["POST"])
def create_product():
    data = request.get_json()

    barcode = data.get("barcode")
    price = data.get("price")
    quantity = data.get("quantity")

    if not barcode or price is None or quantity is None:
        return jsonify({"error": "Missing fields"}), 400

    # fetch from API
    api_data = fetch_product_from_api(barcode)

    if api_data:
        new_product = {
            "id": next_id(),
            "barcode": barcode,
            "name": api_data["name"],
            "brand": api_data["brand"],
            "ingredients": api_data["ingredients"],
            "price": price,
            "quantity": quantity
        }
    else:
        new_product = {
            "id": next_id(),
            "barcode": barcode,
            "name": "Unknown",
            "brand": "Unknown",
            "ingredients": "Unknown",
            "price": price,
            "quantity": quantity
        }

    add_product(new_product)

    return jsonify(new_product), 201


# -------------------------
# PATCH update product
# -------------------------
@app.route("/inventory/<int:product_id>", methods=["PATCH"])
def update_product_route(product_id):
    data = request.get_json()

    updated = update_product(product_id, data)

    if updated:
        return jsonify(updated), 200

    return jsonify({"error": "Product not found"}), 404


# -------------------------
# DELETE product
# -------------------------
@app.route("/inventory/<int:product_id>", methods=["DELETE"])
def delete_product_route(product_id):
    deleted = delete_product(product_id)

    if deleted:
        return jsonify({"message": "Deleted successfully"}), 200

    return jsonify({"error": "Product not found"}), 404


# -------------------------
# External API lookup
# -------------------------
@app.route("/lookup/<barcode>", methods=["GET"])
def lookup_barcode(barcode):
    data = fetch_product_from_api(barcode)

    if data:
        return jsonify(data), 200

    return jsonify({"error": "Product not found in OpenFoodFacts"}), 404


# -------------------------
# Run app
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)