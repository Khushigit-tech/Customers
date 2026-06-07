from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

# Mock data for customers
customers_data = [
    {'id': 1, 'name': 'John Doe', 'email': 'john@example.com', 'phone': '123-456-7890'},
    {'id': 2, 'name': 'Jane Smith', 'email': 'jane@example.com', 'phone': '098-765-4321'},
    {'id': 3, 'name': 'Bob Johnson', 'email': 'bob@example.com', 'phone': '555-666-7777'},
]

# Home route
@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/customers')
def customers():
    return render_template('customers.html', customers=customers_data)

@app.route('/customers/add', methods=['POST'])
def add_customer():
    data = request.get_json() or {}
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    phone = data.get('phone', '').strip()

    if not name or not email or not phone:
        return jsonify({'status': 'error', 'message': 'Name, email, and phone are all required.'}), 400

    new_id = max((customer['id'] for customer in customers_data), default=0) + 1
    new_customer = {'id': new_id, 'name': name, 'email': email, 'phone': phone}
    customers_data.append(new_customer)

    return jsonify({'status': 'success', 'customer': new_customer})

@app.route('/customers/update/<int:customer_id>', methods=['POST'])
def update_customer(customer_id):
    data = request.get_json() or {}
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    phone = data.get('phone', '').strip()

    if not name or not email or not phone:
        return jsonify({'status': 'error', 'message': 'Name, email, and phone are all required.'}), 400

    customer = next((c for c in customers_data if c['id'] == customer_id), None)
    if customer is None:
        return jsonify({'status': 'error', 'message': 'Customer not found.'}), 404

    customer.update({'name': name, 'email': email, 'phone': phone})
    return jsonify({'status': 'success', 'customer': customer})

@app.route('/customers/delete/<int:customer_id>', methods=['DELETE'])
def delete_customer(customer_id):
    index = next((i for i, c in enumerate(customers_data) if c['id'] == customer_id), None)
    if index is None:
        return jsonify({'status': 'error', 'message': 'Customer not found.'}), 404

    deleted_customer = customers_data.pop(index)
    return jsonify({'status': 'success', 'customer': deleted_customer})

@app.route('/about')
def about():
    about_data = {
        'title': 'About Us',
        'description': 'We are a leading company dedicated to providing exceptional services to our customers.',
        'founded': '2020',
        'mission': 'To deliver quality products and services with utmost customer satisfaction.',
        'team_size': '50+'
    }
    return render_template('about.html', about=about_data)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/submit_contact', methods=['POST'])
def submit_contact():
    data = request.json
    # Here you can save to database or send email
    return jsonify({'status': 'success', 'message': 'Thank you for contacting us!'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
