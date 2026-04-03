"""
Demo 7: REST vs GraphQL — Side-by-Side Comparison

This single server exposes BOTH a REST API and a GraphQL API
serving the exact same data, so you can compare response sizes.
"""
from flask import Flask, jsonify, request

app = Flask(__name__)

# ── Fake Database ──
USERS = {
    1: {
        "id": 1,
        "name": "Raghu",
        "email": "raghu@example.com",
        "age": 28,
        "phone": "+91-9876543210",
        "address": "Bangalore, India",
        "company": "TechCorp",
        "role": "Senior Engineer",
        "department": "Backend",
        "joined": "2022-03-15",
        "salary": 2500000,
        "manager_id": 2,
        "skills": ["Python", "Go", "AWS", "Docker", "Kubernetes"],
        "projects": ["payment-gateway", "user-service", "analytics-pipeline"],
        "is_active": True,
        "last_login": "2026-03-31T10:30:00Z",
    },
    2: {
        "id": 2,
        "name": "Priya",
        "email": "priya@example.com",
        "age": 35,
        "phone": "+91-9876543211",
        "address": "Mumbai, India",
        "company": "TechCorp",
        "role": "Engineering Manager",
        "department": "Backend",
        "joined": "2019-01-10",
        "salary": 4000000,
        "manager_id": None,
        "skills": ["Java", "System Design", "Leadership"],
        "projects": ["platform-infra", "hiring-pipeline"],
        "is_active": True,
        "last_login": "2026-03-30T18:00:00Z",
    },
}

ORDERS = {
    1: [
        {"order_id": 101, "item": "Laptop Stand", "price": 2999, "status": "delivered"},
        {"order_id": 102, "item": "Mechanical Keyboard", "price": 8499, "status": "shipped"},
        {"order_id": 103, "item": "USB-C Hub", "price": 1599, "status": "processing"},
    ],
    2: [
        {"order_id": 201, "item": "Monitor Arm", "price": 4599, "status": "delivered"},
    ],
}


# ════════════════════════════════════════════════════
# REST ENDPOINTS — Fixed structure, returns EVERYTHING
# ════════════════════════════════════════════════════

@app.route("/rest/users/<int:user_id>")
def rest_get_user(user_id):
    """REST: Returns ALL 16 fields even if you only need the name."""
    user = USERS.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)


@app.route("/rest/users/<int:user_id>/orders")
def rest_get_orders(user_id):
    """REST: Separate endpoint — requires a SECOND HTTP request."""
    orders = ORDERS.get(user_id, [])
    return jsonify(orders)


# ════════════════════════════════════════════════════
# GRAPHQL ENDPOINT — Client picks exactly what it needs
# ════════════════════════════════════════════════════

@app.route("/graphql", methods=["POST"])
def graphql():
    """
    Simplified GraphQL handler (no library needed for demo).
    Accepts a query that specifies exactly which fields to return.
    """
    body = request.get_json()
    query = body.get("query", "")

    # Parse which fields the client wants (simplified parser for demo)
    result = {}

    # Extract user ID from query
    user_id = None
    if "user(id:" in query:
        start = query.index("user(id:") + 8
        end = query.index(")", start)
        user_id = int(query[start:end].strip())

    if user_id and user_id in USERS:
        user = USERS[user_id]
        # Only return fields that appear in the query
        for field in user:
            if field in query:
                result[field] = user[field]

        # If orders are requested, include them inline (no second request!)
        if "orders" in query:
            result["orders"] = ORDERS.get(user_id, [])

    return jsonify({"data": {"user": result}})


# ════════════════════════════════════════════════════
# DEMO PAGE
# ════════════════════════════════════════════════════

@app.route("/")
def index():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>REST vs GraphQL — Demo 7</title>
        <style>
            body { font-family: monospace; background: #0f0f23; color: #eee; padding: 20px; }
            h1 { color: #e94560; }
            .container { display: flex; gap: 30px; }
            .panel { flex: 1; background: #16213e; padding: 20px; border-radius: 10px; }
            .panel h2 { color: #4ecca3; }
            pre { background: #0f0f23; padding: 15px; border-radius: 6px; overflow-x: auto; font-size: 0.9em; white-space: pre-wrap; }
            button { padding: 10px 20px; margin: 5px; background: #e94560; color: white; border: none; border-radius: 6px; cursor: pointer; font-size: 1em; }
            button:hover { background: #c73e54; }
            .stat { color: #e94560; font-weight: bold; font-size: 1.2em; }
        </style>
    </head>
    <body>
        <h1>REST vs GraphQL — Data Fetching Comparison</h1>
        <p>Task: Get user's <strong>name</strong> and <strong>email</strong>, plus their <strong>orders</strong>.</p>

        <div class="container">
            <div class="panel">
                <h2>REST (2 requests, all fields)</h2>
                <button onclick="fetchRest()">Fetch via REST</button>
                <p>Request 1: <code>GET /rest/users/1</code></p>
                <p>Request 2: <code>GET /rest/users/1/orders</code></p>
                <p>Requests made: <span class="stat" id="rest-requests">0</span></p>
                <p>Response size: <span class="stat" id="rest-size">0</span> bytes</p>
                <pre id="rest-result">Click "Fetch via REST" to see result</pre>
            </div>

            <div class="panel">
                <h2>GraphQL (1 request, exact fields)</h2>
                <button onclick="fetchGraphQL()">Fetch via GraphQL</button>
                <p>Request: <code>POST /graphql</code></p>
                <p>Query: <code>{ user(id:1) { name email orders } }</code></p>
                <p>Requests made: <span class="stat" id="gql-requests">0</span></p>
                <p>Response size: <span class="stat" id="gql-size">0</span> bytes</p>
                <pre id="gql-result">Click "Fetch via GraphQL" to see result</pre>
            </div>
        </div>

        <script>
            async function fetchRest() {
                // Request 1: Get user (ALL fields returned)
                const r1 = await fetch('/rest/users/1');
                const user = await r1.text();
                // Request 2: Get orders (separate request!)
                const r2 = await fetch('/rest/users/1/orders');
                const orders = await r2.text();

                const totalSize = user.length + orders.length;
                document.getElementById('rest-requests').textContent = '2';
                document.getElementById('rest-size').textContent = totalSize;
                document.getElementById('rest-result').textContent =
                    'Response 1 (user - ALL 16 fields):\\n' + JSON.stringify(JSON.parse(user), null, 2) +
                    '\\n\\nResponse 2 (orders):\\n' + JSON.stringify(JSON.parse(orders), null, 2);
            }

            async function fetchGraphQL() {
                // Single request, only name + email + orders
                const r = await fetch('/graphql', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ query: '{ user(id:1) { name email orders } }' })
                });
                const text = await r.text();
                document.getElementById('gql-requests').textContent = '1';
                document.getElementById('gql-size').textContent = text.length;
                document.getElementById('gql-result').textContent =
                    'Response (only requested fields):\\n' + JSON.stringify(JSON.parse(text), null, 2);
            }
        </script>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
