import json
import os

DATA_FILE = 'data.json'

def load_database():
    """Load data from JSON file"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {'users': [], 'transactions': []}

def save_database(data):
    """Save data to JSON file"""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def validate_email(email):
    """Simple email validation"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def get_user_by_id(user_id):
    """Get user by ID"""
    db = load_database()
    return next((u for u in db['users'] if u['id'] == user_id), None)

def get_user_by_email(email):
    """Get user by email"""
    db = load_database()
    return next((u for u in db['users'] if u['email'] == email), None)