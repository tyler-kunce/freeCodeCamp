'''

TO-DO
--------------------------------
Done: init, deposit, get_balance, check_funds, withdraw, transfer, 
Next (in order): str, chart

'''

class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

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

    def transfer(self, amount, destination):
        if self.withdraw(amount, description=f'Transfer to {destination.name}') is True:
            destination.deposit(amount, description=f'Transfer from {self.name}')
            return True
        else:
            return False
        
    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        else:
            return True
        
        # More efficient expression of the if/else statement:
        # return ( amount <= self.get_balance() )

    def __str__(self):
        pass

def create_spend_chart(categories):
    pass

""" food = Category('Food')
food.deposit(1000, 'initial deposit')
clothing = Category('Clothing')
print(food.withdraw(10.15, 'groceries'))
print(food.ledger)
print(food.withdraw(5000, 'too much'))
print(food.ledger)
print(food.get_balance())
print(food.transfer(250, 'clothing'))
 """

food = Category('Food')
food.deposit(25, 'initial deposit')
clothing = Category('Clothing')
print(food.transfer(50, clothing))
# print(food.ledger)
# print(clothing.ledger)