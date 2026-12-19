class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})
        return self.ledger

    def withdraw(self, amount, description=''):
        if self.check_funds():
            self.ledger.append({'amount': amount, 'description': description})
            return self.ledger
            return True
        else:
            return False

    def get_balance(self):
        amounts = [entry['amount'] for entry in self.ledger]
        return sum(amounts)

    def check_funds(self, amount):
        pass

def create_spend_chart(categories):
    pass