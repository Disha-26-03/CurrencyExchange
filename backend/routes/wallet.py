from flask import Blueprint, request, jsonify

wallet_bp = Blueprint('wallet', __name__)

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

@wallet_bp.route('/<int:user_id>', methods=['GET'])
def get_wallet(user_id):
    db = load_data()
    user = next((u for u in db['users'] if u['id'] == user_id), None)
    
    if not user:
        return jsonify({'success': False, 'error': 'User not found'}), 404
    
    return jsonify({
        'success': True,
        'user_id': user_id,
        'wallets': user['wallets']
    })

@wallet_bp.route('/<int:user_id>/update', methods=['PUT'])
def update_wallet(user_id):
    data = request.json
    currency = data.get('currency')
    amount = data.get('amount')
    
    if not currency or amount is None:
        return jsonify({'success': False, 'error': 'Missing currency or amount'}), 400
    
    db = load_data()
    user = next((u for u in db['users'] if u['id'] == user_id), None)
    
    if not user:
        return jsonify({'success': False, 'error': 'User not found'}), 404
    
    if currency not in user['wallets']:
        user['wallets'][currency] = 0.0
    
    user['wallets'][currency] = float(amount)
    save_data(db)
    
    return jsonify({
        'success': True,
        'message': 'Wallet updated',
        'wallets': user['wallets']
    })

@wallet_bp.route('/transfer', methods=['POST'])
def transfer():
    data = request.json
    from_user_id = data.get('from_user_id')
    to_user_id = data.get('to_user_id')
    currency = data.get('currency')
    amount = data.get('amount')
    
    if not all([from_user_id, to_user_id, currency, amount]):
        return jsonify({'success': False, 'error': 'Missing required fields'}), 400
    
    amount = float(amount)
    
    db = load_data()
    from_user = next((u for u in db['users'] if u['id'] == from_user_id), None)
    to_user = next((u for u in db['users'] if u['id'] == to_user_id), None)
    
    if not from_user or not to_user:
        return jsonify({'success': False, 'error': 'User not found'}), 404
    
    if from_user['wallets'].get(currency, 0) < amount:
        return jsonify({'success': False, 'error': 'Insufficient balance'}), 400
    
    from_user['wallets'][currency] -= amount
    
    if currency not in to_user['wallets']:
        to_user['wallets'][currency] = 0.0
    to_user['wallets'][currency] += amount
    
    from datetime import datetime
    transaction = {
        'id': len(db['transactions']) + 1,
        'from_user_id': from_user_id,
        'to_user_id': to_user_id,
        'currency': currency,
        'amount': amount,
        'timestamp': datetime.now().isoformat()
    }
    db['transactions'].append(transaction)
    
    save_data(db)
    
    return jsonify({
        'success': True,
        'message': 'Transfer successful',
        'transaction': transaction
    })

