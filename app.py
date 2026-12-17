import os
import sqlite3
import pickle
import numpy as np
from datetime import datetime
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-this-secret")

DATABASE = 'database.db'
MODEL_PATH = 'model.pkl'

# -------------------- LOAD MODEL --------------------
if os.path.exists(MODEL_PATH):
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
else:
    model = None


# -------------------- DB CONNECTION --------------------
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# -------------------- INIT DB --------------------
def init_db():
    with app.app_context():
        db = get_db()

        db.execute('''CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT UNIQUE,
            password_hash TEXT,
            role TEXT
        )''')

        db.execute('''CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            category TEXT,
            base_price REAL,
            stock INTEGER,
            demand_score REAL,
            competitor_price REAL,
            cart_additions INTEGER DEFAULT 0
        )''')

        db.execute('''CREATE TABLE IF NOT EXISTS sales_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER,
            predicted_price REAL,
            timestamp DATETIME
        )''')

        # Seed admin
        admin = db.execute('SELECT * FROM users WHERE role="admin"').fetchone()
        if not admin:
            db.execute(
                'INSERT INTO users (name, email, password_hash, role) VALUES (?,?,?,?)',
                ('Admin', 'admin@prostore.in', generate_password_hash('admin123'), 'admin')
            )

        # Seed products if empty
        if not db.execute('SELECT * FROM products').fetchone():
            items = [
                ('Surface Laptop Studio 2', 'Gadgets', 219990, 50, 85, 215000),
                ('HoloLens 3 Enterprise', 'Gadgets', 345000, 10, 95, 340000),
                ('Surface Pro 9', 'Gadgets', 105000, 30, 70, 108000),
                ('Azure Home Server', 'Gadgets', 75000, 20, 40, 72000)
            ]
            db.executemany(
                'INSERT INTO products (name, category, base_price, stock, demand_score, competitor_price) VALUES (?,?,?,?,?,?)',
                items
            )

        db.commit()


# -------------------- ROUTES --------------------
@app.route('/login')
def login_page():
    return render_template('login.html')

@app.route('/admin')
def admin_page():
    return render_template('admin.html')
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/products')
def get_products():
    db = get_db()
    products = db.execute('SELECT * FROM products').fetchall()
    hour = datetime.now().hour
    result = []

    for p in products:
        p = dict(p)

        if model:
            features = np.array([[p['base_price'], p['demand_score'], p['stock'],
                                  p['cart_additions'], p['competitor_price'], hour]])
            dynamic_price = round(float(model.predict(features)[0]), 2)
        else:
            dynamic_price = p['base_price']

        p['dynamic_price'] = dynamic_price
        result.append(p)

    return jsonify(result)


@app.route('/add-to-cart', methods=['POST'])
def add_to_cart():
    product_id = request.json.get('product_id')
    db = get_db()
    db.execute(
        'UPDATE products SET cart_additions = cart_additions + 1, demand_score = demand_score + 1 WHERE id=?',
        (product_id,)
    )
    db.commit()
    return jsonify({"success": True})


@app.route('/checkout', methods=['POST'])
def checkout():
    cart = request.json.get('cart', [])
    db = get_db()

    for item in cart:
        db.execute(
            'UPDATE products SET stock = stock - ?, demand_score = demand_score + 5 WHERE id=?',
            (item['qty'], item['id'])
        )

        db.execute(
            'INSERT INTO sales_logs (product_id, predicted_price, timestamp) VALUES (?,?,?)',
            (item['id'], item['price'], datetime.now())
        )

    db.commit()
    return jsonify({"success": True})


@app.route('/admin/stats')
def admin_stats():
    db = get_db()

    revenue = db.execute(
        'SELECT SUM(predicted_price) as total FROM sales_logs'
    ).fetchone()['total'] or 0

    logs = db.execute('''
        SELECT p.name, s.predicted_price, s.timestamp
        FROM sales_logs s
        JOIN products p ON s.product_id = p.id
        ORDER BY s.timestamp DESC
        LIMIT 50
    ''').fetchall()

    return jsonify({
        "total_revenue": revenue,
        "logs": [dict(l) for l in logs]
    })


if __name__ == '__main__':
    init_db()
    app.run(debug=True)