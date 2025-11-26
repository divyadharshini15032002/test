class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        # Add amount to balance
        if amount > 0:
            self.balance += amount
        else:
            raise ValueError("Deposit amount must be positive.")

    def withdraw(self, amount):
        # Subtract amount from balance if sufficient funds
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount

    def check_balance(self):
        # Return current balance
        return self.balance

    def account_info(self):
        # Return account holder and balance
        return f"Account Holder: {self.account_holder}, Balance: {self.balance}"


# Test
account = BankAccount("Alice", 1000)
account.deposit(500)
account.withdraw(200)

print(account.check_balance())     # Should print: 1300
print(account.account_info()) 
