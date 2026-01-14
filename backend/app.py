# ============================================
# backend/app.py
# ============================================
from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import json
from datetime import datetime
import requests

app = Flask(__name__)
CORS(app)


DATA_FILE = 'data.json'

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {'users': [], 'transactions': []}

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

# ============================================
# 1. Currency Conversion API
# ============================================
@app.route('/api/currency/convert', methods=['POST'])
def convert_currency():
    data = request.json
    from_currency = data.get('from')
    to_currency = data.get('to')
    amount = float(data.get('amount', 0))
    
    # Using exchangerate-api.com (free tier)
    try:
        url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
        response = requests.get(url)
        rates = response.json()['rates']
        
        converted_amount = amount * rates[to_currency]
        
        return jsonify({
            'success': True,
            'from': from_currency,
            'to': to_currency,
            'original_amount': amount,
            'converted_amount': round(converted_amount, 2),
            'exchange_rate': rates[to_currency]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

# ============================================
# 2. User SignUp API
# ============================================
@app.route('/api/auth/signup', methods=['POST'])
def signup():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    name = data.get('name')
    
    db = load_data()
    
    # Check if user exists
    if any(u['email'] == email for u in db['users']):
        return jsonify({'success': False, 'error': 'User already exists'}), 400
    
    # Create new user
    user = {
        'id': len(db['users']) + 1,
        'email': email,
        'password': password,  # In production, hash this!
        'name': name,
        'wallets': {
            'USD': 1000.0,  # Default balance
            'EUR': 0.0,
            'GBP': 0.0,
            'INR': 0.0
        },
        'profile_photo': None,
        'created_at': datetime.now().isoformat()
    }
    
    db['users'].append(user)
    save_data(db)
    
    return jsonify({
        'success': True,
        'user': {
            'id': user['id'],
            'email': user['email'],
            'name': user['name'],
            'wallets': user['wallets']
        }
    })

# ============================================
# 3. User SignIn API
# ============================================
@app.route('/api/auth/signin', methods=['POST'])
def signin():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    
    db = load_data()
    
    user = next((u for u in db['users'] if u['email'] == email and u['password'] == password), None)
    
    if not user:
        return jsonify({'success': False, 'error': 'Invalid credentials'}), 401
    
    return jsonify({
        'success': True,
        'user': {
            'id': user['id'],
            'email': user['email'],
            'name': user['name'],
            'wallets': user['wallets'],
            'profile_photo': user.get('profile_photo')
        }
    })

# ============================================
# 4. Get User Balance/Wallet
# ============================================
@app.route('/api/wallet/<int:user_id>', methods=['GET'])
def get_wallet(user_id):
    db = load_data()
    user = next((u for u in db['users'] if u['id'] == user_id), None)
    
    if not user:
        return jsonify({'success': False, 'error': 'User not found'}), 404
    
    return jsonify({
        'success': True,
        'wallets': user['wallets']
    })

# ============================================
# 5. Update User Balance
# ============================================
@app.route('/api/wallet/<int:user_id>/update', methods=['PUT'])
def update_wallet(user_id):
    data = request.json
    currency = data.get('currency')
    amount = float(data.get('amount'))
    
    db = load_data()
    user = next((u for u in db['users'] if u['id'] == user_id), None)
    
    if not user:
        return jsonify({'success': False, 'error': 'User not found'}), 404
    
    if currency not in user['wallets']:
        user['wallets'][currency] = 0.0
    
    user['wallets'][currency] = amount
    save_data(db)
    
    return jsonify({
        'success': True,
        'wallets': user['wallets']
    })

# ============================================
# 6. Upload Profile Photo
# ============================================
@app.route('/api/user/<int:user_id>/profile-photo', methods=['POST'])
def upload_photo(user_id):
    data = request.json
    photo_url = data.get('photo_url')  # Base64 or URL
    
    db = load_data()
    user = next((u for u in db['users'] if u['id'] == user_id), None)
    
    if not user:
        return jsonify({'success': False, 'error': 'User not found'}), 404
    
    user['profile_photo'] = photo_url
    save_data(db)
    
    return jsonify({
        'success': True,
        'message': 'Profile photo updated',
        'photo_url': photo_url
    })

# ============================================
# 7. Send Money Between Wallets
# ============================================
@app.route('/api/wallet/transfer', methods=['POST'])
def transfer_money():
    data = request.json
    from_user_id = int(data.get('from_user_id'))
    to_user_id = int(data.get('to_user_id'))
    from_currency = data.get('from_currency')
    to_currency = data.get('to_currency')
    amount = float(data.get('amount'))
    
    db = load_data()
    
    from_user = next((u for u in db['users'] if u['id'] == from_user_id), None)
    to_user = next((u for u in db['users'] if u['id'] == to_user_id), None)
    
    if not from_user or not to_user:
        return jsonify({'success': False, 'error': 'User not found'}), 404
    
    # Check balance
    if from_user['wallets'].get(from_currency, 0) < amount:
        return jsonify({'success': False, 'error': 'Insufficient balance'}), 400
    
    # Convert currency if needed
    if from_currency != to_currency:
        try:
            url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
            response = requests.get(url)
            rate = response.json()['rates'][to_currency]
            converted_amount = amount * rate
        except:
            return jsonify({'success': False, 'error': 'Currency conversion failed'}), 400
    else:
        converted_amount = amount
    
    # Deduct from sender
    from_user['wallets'][from_currency] -= amount
    
    # Add to receiver
    if to_currency not in to_user['wallets']:
        to_user['wallets'][to_currency] = 0.0
    to_user['wallets'][to_currency] += converted_amount
    
    # Record transaction
    transaction = {
        'id': len(db['transactions']) + 1,
        'from_user_id': from_user_id,
        'to_user_id': to_user_id,
        'from_currency': from_currency,
        'to_currency': to_currency,
        'amount': amount,
        'converted_amount': converted_amount,
        'timestamp': datetime.now().isoformat()
    }
    db['transactions'].append(transaction)
    
    save_data(db)
    
    return jsonify({
        'success': True,
        'message': 'Transfer successful',
        'transaction': transaction
    })

# ============================================
# Get All Users (for testing)
# ============================================
@app.route('/api/users', methods=['GET'])
def get_users():
    db = load_data()
    users = [{
        'id': u['id'],
        'email': u['email'],
        'name': u['name'],
        'wallets': u['wallets']
    } for u in db['users']]
    
    return jsonify({'success': True, 'users': users})

# ============================================
# Health Check
# ============================================
@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'success': True, 'message': 'Server is running'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)