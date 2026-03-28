from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route("/api/customers", methods=["GET"])
def get_customers():
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 5))

    file_path = os.path.join(BASE_DIR, "data", "customers.json")

    with open(file_path) as f:
        customers = json.load(f)

    start = (page - 1) * limit
    end = start + limit

    return jsonify(customers[start:end])

print("🔥 Flask starting...")

app.run(host="0.0.0.0", port=5000, debug=True)