class BankAccount:
    
    def __init__(self, balance):
        if balance < 0:
            raise ValueError("Balance cannot be negative")
        self.balance = balance
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amound Deposited: ", amount)
            return True
        print ("Invalid Amount")
        return False
     

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid Amount")
            return False
        elif amount <= self.balance:
            self.balance -= amount
            print("Amount  Withdrawn: ", amount)
            return True
        else:
            print("insufficient balance!")
            return False

    def display_balance(self):
        print("Available Balance: ", self.balance)

account1 = BankAccount(1000)
account1.deposit(500)
account1.withdraw(200)
account1.display_balance()


