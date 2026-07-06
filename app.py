from flask import Flask, jsonify, request
from api_helper import get_product_by_barcode
app = Flask(__name__)

# Mock database
inventory = [
    {
        "id": 1,
        "product_name": "Organic Almond Milk",
        "brand": "Silk",
        "quantity": 20,
        "price": 350,
        "barcode": "123456789"
    },
    {
        "id": 2,
        "product_name": "Whole Wheat Bread",
        "brand": "Nature's Own",
        "quantity": 15,
        "price": 200,
        "barcode": "987654321"
    }
]

# Home Route
@app.route("/")
def home():
    return jsonify({"message": "Welcome to the Store Manager API"})


# GET all inventory
@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory)


# GET one item
@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            return jsonify(item)

    return jsonify({"error": "Item not found"}), 404


# POST new item
@app.route("/inventory", methods=["POST"])
def add_item():
    data = request.get_json()

    new_item = {
        "id": len(inventory) + 1,
        "product_name": data["product_name"],
        "brand": data["brand"],
        "quantity": data["quantity"],
        "price": data["price"],
        "barcode": data["barcode"]
    }

    inventory.append(new_item)

    return jsonify(new_item), 201


# PATCH update item
@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):
    data = request.get_json()

    for item in inventory:
        if item["id"] == item_id:
            item["product_name"] = data.get("product_name", item["product_name"])
            item["brand"] = data.get("brand", item["brand"])
            item["quantity"] = data.get("quantity", item["quantity"])
            item["price"] = data.get("price", item["price"])
            item["barcode"] = data.get("barcode", item["barcode"])

            return jsonify(item)

    return jsonify({"error": "Item not found"}), 404


# DELETE item
@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            inventory.remove(item)
            return jsonify({"message": "Item deleted successfully"})

    return jsonify({"error": "Item not found"}), 404

@app.route("/product/<barcode>", methods=["GET"])
def fetch_product(barcode):
    product = get_product_by_barcode(barcode)

    if product:
        return jsonify(product)

    return jsonify({"error": "Product not found"}), 404
if __name__ == "__main__":
    app.run(debug=True)