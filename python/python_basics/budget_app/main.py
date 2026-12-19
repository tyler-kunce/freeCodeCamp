'''

TO-DO
--------------------------------
Done: init, deposit, get_balance, check_funds, withdraw, 
Next (in order): transfer, str, chart

'''

class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})
        return self.ledger

    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            withdraw_amount = 0 - amount
            self.ledger.append({'amount': withdraw_amount, 'description': description})
            return True
        else:
            return False

    def get_balance(self):
        amounts = [entry['amount'] for entry in self.ledger]
        return sum(amounts)

    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        else:
            return True
        
        # More efficient expression of the if/else statement:
        # return ( amount <= self.get_balance() )

def create_spend_chart(categories):
    pass

food = Category('Food')
food.deposit(1000, 'initial deposit')
print(food.withdraw(10.15, 'groceries'))
print(food.ledger)
print(food.withdraw(5000, 'too much'))
print(food.ledger)
print(food.get_balance())