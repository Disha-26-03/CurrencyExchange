from flask import Blueprint, request, jsonify
from datetime import datetime

auth_bp = Blueprint('auth', __name__)

def load_data():
    import json
    import os
    if os.path.exists('data.json'):
        with open('data.json', 'r') as f:
            return json.load(f)
    return {'users': [], 'transactions': []}

def save_data(data):
    import json
    with open('data.json', 'w') as f:
        json.dump(data, f, indent=2)

@auth_bp.route('/signup', methods=['POST'])
def signup():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    name = data.get('name')
    
    if not email or not password or not name:
        return jsonify({'success': False, 'error': 'Missing required fields'}), 400
    
    db = load_data()
    
    if any(u['email'] == email for u in db['users']):
        return jsonify({'success': False, 'error': 'User already exists'}), 400
    
    user = {
        'id': len(db['users']) + 1,
        'email': email,
        'password': password,
        'name': name,
        'wallets': {'USD': 1000.0, 'EUR': 0.0, 'GBP': 0.0, 'INR': 0.0},
        'profile_photo': None,
        'created_at': datetime.now().isoformat()
    }
    
    db['users'].append(user)
    save_data(db)
    
    return jsonify({
        'success': True,
        'message': 'User registered successfully',
        'user': {
            'id': user['id'],
            'email': user['email'],
            'name': user['name'],
            'wallets': user['wallets']
        }
    }), 201

@auth_bp.route('/signin', methods=['POST'])
def signin():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    
    if not email or not password:
        return jsonify({'success': False, 'error': 'Missing credentials'}), 400
    
    db = load_data()
    user = next((u for u in db['users'] if u['email'] == email and u['password'] == password), None)
    
    if not user:
        return jsonify({'success': False, 'error': 'Invalid credentials'}), 401
    
    return jsonify({
        'success': True,
        'message': 'Login successful',
        'user': {
            'id': user['id'],
            'email': user['email'],
            'name': user['name'],
            'wallets': user['wallets'],
            'profile_photo': user.get('profile_photo')
        }
    })