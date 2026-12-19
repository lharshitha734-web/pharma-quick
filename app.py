from flask import Flask, render_template_string, request, redirect, session

app = Flask(__name__)
app.secret_key = "pharma123"

MEDICINES = [
    {"id": 1, "name": "Paracetamol 650", "price": 30, "stock": "In Stock", "use": "Fever & Pain"},
    {"id": 2, "name": "Azithromycin 500", "price": 120, "stock": "In Stock", "use": "Infection"},
    {"id": 3, "name": "Cetirizine 10mg", "price": 25, "stock": "In Stock", "use": "Cold & Allergy"},
    {"id": 4, "name": "Vitamin C + Zinc", "price": 95, "stock": "In Stock", "use": "Immunity"},
    {"id": 5, "name": "Omeprazole 20mg", "price": 65, "stock": "Low Stock", "use": "Acidity / Gas"},
    {"id": 6, "name": "Dolo 650", "price": 32, "stock": "In Stock", "use": "Fever"},
]

BASE = """
<html><head><title>Pharma Quick</title>
<link rel="manifest" href="/manifest.json">
<meta name="theme-color" content="#0b5ed7">
<link rel="apple-touch-icon" href="https://cdn-icons-png.flaticon.com/512/2966/2966482.png">
<style>
body{font-family:Arial;background:#f0f8ff;margin:0;padding:20px}
.top{background:#0d6efd;color:white;padding:15px;border-radius:10px;display:flex;justify-content:space-between}
.card{background:white;padding:15px;margin:10px 0;border-radius:10px;box-shadow:0 2px 5px #ccc}
a.btn,button{background:#0d6efd;color:white;padding:8px 15px;border:none;border-radius:5px;text-decoration:none;cursor:pointer}
input{padding:8px;width:100%;margin:5px 0}
</style></head><body>
<div class=top><b>💊 PHARMA QUICK</b><div><a href="/" style="color:white">Home</a> | <a href="/cart" style="color:white">Cart 🛒</a> | <a href="/orders" style="color:white">Orders</a></div></div>
{% block body %}{% endblock %}
</body></html>
"""

@app.route("/")
def home():
    html = BASE.replace("{% block body %}{% endblock %}", """
    <h2>Order Medicines - Fast Delivery in 30 mins</h2>
    {% for m in meds %}
    <div class=card>
    <b>{{m.name}}</b> - ₹{{m.price}} <br>Use: {{m.use}} | {{m.stock}}<br><br>
    <a class=btn href="/add/{{m.id}}">Add to Cart +</a>
    </div>
    {% endfor %}
    """)
    return render_template_string(html, meds=MEDICINES)

@app.route("/add/<int:mid>")
def add(mid):
    cart = session.get("cart", [])
    cart.append(mid)
    session["cart"] = cart
    return redirect("/")

@app.route("/cart")
def cart():
    cart = session.get("cart", [])
    items = [m for m in MEDICINES if m["id"] in cart]
    total = sum(m["price"] for m in items)
    html = BASE.replace("{% block body %}{% endblock %}", """
    <h2>Your Cart 🛒</h2>
    {% for m in items %}<div class=card>{{m.name}} - ₹{{m.price}}</div>{% endfor %}
    <h3>Total: ₹{{total}}</h3>
    <form action="/checkout" method="post">
    Name: <input name="name" required>
    Phone: <input name="phone" required>
    Address: <input name="address" required>
    <button>Place Order - Cash on Delivery</button>
    </form>
    """)
    return render_template_string(html, items=items, total=total)

@app.route("/checkout", methods=["POST"])
def checkout():
    orders = session.get("orders", [])
    orders.append({"name": request.form["name"], "phone": request.form["phone"], "address": request.form["address"]})
    session["orders"] = orders
    session["cart"] = []
    return redirect("/orders")

@app.route("/orders")
def orders():
    orders = session.get("orders", [])
    html = BASE.replace("{% block body %}{% endblock %}", """
    <h2>✅ Order Placed Successfully!</h2>
    {% for o in orders %}<div class=card><b>{{o.name}}</b> - {{o.phone}}<br>{{o.address}}<br>Status: <b style="color:green">Confirmed - Delivery in 30 mins</b></div>{% endfor %}
    {% if not orders %}<p>No orders yet. <a href="/">Order Now</a></p>{% endif %}
    """)
    return render_template_string(html, orders=orders)
@app.route("/manifest.json")
def manifest():
    from flask import send_file
    return send_file("manifest.json")

if __name__ == "__main__":
    app.run(debug=True)