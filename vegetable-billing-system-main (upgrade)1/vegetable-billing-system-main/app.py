from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from functools import wraps
import json
import os
from datetime import datetime
from config import SECRET_KEY

app = Flask(__name__)
app.secret_key = SECRET_KEY

# Admin credentials
ADMIN_CREDENTIALS = {
    "admin": "admin123"
}

# Staff credentials file
STAFF_CREDENTIALS_FILE = 'data/staff_credentials.json'

# Load staff credentials from file
def load_staff_credentials():
    try:
        with open(STAFF_CREDENTIALS_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

# Save staff credentials to file
def save_staff_credentials(credentials):
    os.makedirs('data', exist_ok=True)
    with open(STAFF_CREDENTIALS_FILE, 'w') as f:
        json.dump(credentials, f, indent=4)

# Load products
def load_products():
    with open('data/products.json', 'r') as f:
        return json.load(f)

# Save products
def save_products(products):
    with open('data/products.json', 'w') as f:
        json.dump(products, f, indent=4)

# Get all unique categories
def get_categories():
    products = load_products()
    categories = sorted(list(set(p.get('category', 'Other') for p in products)))
    # Move 'More' category to the end
    if 'More' in categories:
        categories.remove('More')
        categories.append('More')
    return categories

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'staff_name' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Admin login required decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_name' not in session:
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

# Routes
@app.route('/')
def index():
    if 'staff_name' in session:
        return redirect(url_for('billing'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        staff_name = data.get('staff_name', '').strip()
        password = data.get('password', '').strip()
        action = data.get('action', 'login')  # 'login' or 'register'
        
        if not staff_name or not password:
            return jsonify({'success': False, 'message': 'Please enter staff name and password'}), 400
        
        staff_credentials = load_staff_credentials()
        
        # Registration (first-time setup)
        if action == 'register':
            if staff_name in staff_credentials:
                return jsonify({'success': False, 'message': 'Staff name already registered. Please login instead.'}), 400
            
            if len(password) < 4:
                return jsonify({'success': False, 'message': 'Password must be at least 4 characters'}), 400
            
            # Register new staff
            staff_credentials[staff_name] = password
            save_staff_credentials(staff_credentials)
            
            # Auto-login after registration
            session['staff_name'] = staff_name
            return jsonify({'success': True, 'message': 'Registration successful! Logging in...'})
        
        # Login
        else:
            if staff_name not in staff_credentials:
                return jsonify({'success': False, 'message': 'Staff name not found. Please register first.'}), 401
            
            if staff_credentials[staff_name] != password:
                return jsonify({'success': False, 'message': 'Incorrect password'}), 401
            
            session['staff_name'] = staff_name
            return jsonify({'success': True})
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        data = request.get_json()
        admin_name = data.get('admin_name')
        password = data.get('password')
        
        if admin_name in ADMIN_CREDENTIALS and ADMIN_CREDENTIALS[admin_name] == password:
            session['admin_name'] = admin_name
            return jsonify({'success': True})
        else:
            return jsonify({'success': False, 'message': 'Invalid admin credentials'}), 401
    
    return render_template('admin_login.html')

@app.route('/admin-logout')
def admin_logout():
    if 'admin_name' in session:
        session.pop('admin_name')
    return redirect(url_for('admin_login'))

@app.route('/billing')
@login_required
def billing():
    return render_template('billing.html', staff_name=session['staff_name'])

@app.route('/admin')
@admin_required
def admin_panel():
    categories = get_categories()
    return render_template('admin.html', admin_name=session['admin_name'], categories=categories)

@app.route('/api/products')
@login_required
def get_products():
    products = load_products()
    return jsonify(products)

@app.route('/api/categories')
def get_categories_api():
    categories = get_categories()
    return jsonify(categories)

@app.route('/api/products/category/<category>')
@login_required
def get_products_by_category(category):
    products = load_products()
    category_products = [p for p in products if p.get('category', 'Other') == category]
    return jsonify(category_products)

@app.route('/api/update-stock', methods=['POST'])
@login_required
def update_stock():
    data = request.get_json()
    product_id = data.get('product_id')
    quantity = data.get('quantity')
    
    if not product_id or not quantity:
        return jsonify({'success': False, 'message': 'Missing product_id or quantity'}), 400
    
    products = load_products()
    product = next((p for p in products if p['id'] == product_id), None)
    
    if not product:
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    
    # Prevent stock from going below 0
    if product['stock'] < quantity:
        return jsonify({'success': False, 'message': 'Insufficient stock'}), 400
    
    # Update stock
    product['stock'] -= quantity
    save_products(products)
    
    return jsonify({
        'success': True,
        'product_id': product_id,
        'new_stock': product['stock']
    })

# Admin endpoints for product management
@app.route('/api/admin/products', methods=['GET'])
@admin_required
def admin_get_products():
    products = load_products()
    return jsonify(products)

@app.route('/api/admin/product', methods=['POST'])
@admin_required
def admin_add_product():
    data = request.get_json()
    products = load_products()
    
    # Validate required fields
    required_fields = ['name', 'category', 'price', 'stock', 'unit']
    if not all(field in data for field in required_fields):
        return jsonify({'success': False, 'message': 'Missing required fields'}), 400
    
    # Generate new ID
    new_id = max([p['id'] for p in products], default=0) + 1
    
    new_product = {
        'id': new_id,
        'name': data['name'],
        'category': data['category'],
        'price': float(data['price']),
        'stock': float(data['stock']),
        'unit': data['unit'],
        'image': data.get('image', 'https://via.placeholder.com/150')
    }
    
    products.append(new_product)
    save_products(products)
    
    return jsonify({'success': True, 'product': new_product}), 201

@app.route('/api/admin/product/<int:product_id>', methods=['PUT'])
@admin_required
def admin_update_product(product_id):
    data = request.get_json()
    products = load_products()
    product = next((p for p in products if p['id'] == product_id), None)
    
    if not product:
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    
    # Update fields
    product['name'] = data.get('name', product['name'])
    product['category'] = data.get('category', product['category'])
    product['price'] = float(data.get('price', product['price']))
    product['stock'] = float(data.get('stock', product['stock']))
    product['unit'] = data.get('unit', product['unit'])
    if 'image' in data:
        product['image'] = data['image']
    
    save_products(products)
    
    return jsonify({'success': True, 'product': product})

@app.route('/api/admin/product/<int:product_id>', methods=['DELETE'])
@admin_required
def admin_delete_product(product_id):
    products = load_products()
    products = [p for p in products if p['id'] != product_id]
    save_products(products)
    
    return jsonify({'success': True, 'message': 'Product deleted successfully'})

@app.route('/api/admin/stock/<int:product_id>', methods=['PUT'])
@admin_required
def admin_update_stock(product_id):
    data = request.get_json()
    products = load_products()
    product = next((p for p in products if p['id'] == product_id), None)
    
    if not product:
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    
    product['stock'] = float(data.get('stock', product['stock']))
    save_products(products)
    
    return jsonify({'success': True, 'product': product})

@app.route('/payment')
@login_required
def payment_page():
    return render_template('payment.html')

@app.route('/payment', methods=['POST'])
@login_required
def process_payment():
    data = request.get_json()
    cart = data.get('cart', [])
    payment_method = data.get('payment_method')
    
    # Calculate totals
    subtotal = sum(item['price'] * item['quantity'] for item in cart)
    tax = subtotal * 0.05  # 5% GST
    total = subtotal + tax
    
    # Build category-wise summary
    category_summary = {}
    for item in cart:
        category = item.get('category', 'Other')
        if category not in category_summary:
            category_summary[category] = {
                'items': [],
                'subtotal': 0
            }
        category_summary[category]['items'].append(item)
        category_summary[category]['subtotal'] += item['price'] * item['quantity']
    
    # Create bill record
    bill_data = {
        'timestamp': datetime.now().isoformat(),
        'staff': session['staff_name'],
        'items': cart,
        'category_summary': category_summary,
        'subtotal': subtotal,
        'gst': tax,
        'total': total,
        'payment_method': payment_method
    }
    
    # Save bill to file
    bills_dir = 'data/bills'
    os.makedirs(bills_dir, exist_ok=True)
    bill_id = datetime.now().strftime('%Y%m%d_%H%M%S')
    with open(f'{bills_dir}/bill_{bill_id}.json', 'w') as f:
        json.dump(bill_data, f, indent=2)
    
    return jsonify({
        'success': True,
        'bill_id': bill_id,
        'subtotal': subtotal,
        'gst': tax,
        'total': total,
        'payment_method': payment_method,
        'items': cart,
        'category_summary': category_summary
    })

@app.route('/receipt/<bill_id>')
@login_required
def receipt(bill_id):
    try:
        with open(f'data/bills/bill_{bill_id}.json', 'r') as f:
            bill_data = json.load(f)
        return render_template('receipt.html', bill=bill_data, bill_id=bill_id)
    except FileNotFoundError:
        return redirect(url_for('billing'))

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', staff_name=session['staff_name'])

if __name__ == '__main__':
    app.run(debug=True)