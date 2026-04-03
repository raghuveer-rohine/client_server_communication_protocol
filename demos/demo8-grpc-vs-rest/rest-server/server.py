"""
REST Server for the gRPC vs REST benchmark.
Simple Flask API returning JSON.
"""
from flask import Flask, jsonify

app = Flask(__name__)

USERS = {
    1: {"id": 1, "name": "Raghu", "email": "raghu@example.com", "role": "Senior Engineer", "department": "Backend"},
    2: {"id": 2, "name": "Priya", "email": "priya@example.com", "role": "Engineering Manager", "department": "Backend"},
}

@app.route("/api/users/<int:user_id>")
def get_user(user_id):
    user = USERS.get(user_id)
    if not user:
        return jsonify({"error": "not found"}), 404
    return jsonify(user)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
