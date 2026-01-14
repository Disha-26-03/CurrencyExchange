class User:
    def __init__(self, id, email, password, name, wallets=None, profile_photo=None):
        self.id = id
        self.email = email
        self.password = password
        self.name = name
        self.wallets = wallets or {
            'USD': 1000.0,
            'EUR': 0.0,
            'GBP': 0.0,
            'INR': 0.0
        }
        self.profile_photo = profile_photo
    
    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'name': self.name,
            'wallets': self.wallets,
            'profile_photo': self.profile_photo
        }
    
    def to_dict_safe(self):
        """Return user data without password"""
        return {
            'id': self.id,
            'email': self.email,
            'name': self.name,
            'wallets': self.wallets,
            'profile_photo': self.profile_photo
        }