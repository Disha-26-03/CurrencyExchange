from flask import Blueprint, request, jsonify
import requests

currency_bp = Blueprint('currency', __name__)

@currency_bp.route('/convert', methods=['POST'])
def convert():
    data = request.json
    from_currency = data.get('from')
    to_currency = data.get('to')
    amount = data.get('amount')
    
    if not all([from_currency, to_currency, amount]):
        return jsonify({'success': False, 'error': 'Missing required fields'}), 400
    
    amount = float(amount)
    
    try:
        url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        rates = response.json()['rates']
        
        if to_currency not in rates:
            return jsonify({'success': False, 'error': 'Invalid currency'}), 400
        
        converted_amount = amount * rates[to_currency]
        
        return jsonify({
            'success': True,
            'from': from_currency,
            'to': to_currency,
            'original_amount': amount,
            'converted_amount': round(converted_amount, 2),
            'exchange_rate': rates[to_currency]
        })
    except requests.RequestException as e:
        return jsonify({'success': False, 'error': 'Currency API error'}), 500

@currency_bp.route('/rates/<currency>', methods=['GET'])
def get_rates(currency):
    try:
        url = f"https://api.exchangerate-api.com/v4/latest/{currency}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        
        return jsonify({
            'success': True,
            'base': currency,
            'rates': data['rates']
        })
    except requests.RequestException:
        return jsonify({'success': False, 'error': 'Currency API error'}), 500
