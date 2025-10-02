class Account:
    def __init__(self, owner, balance=0):
        self.o = owner
        self.b = balance

    def deposit(self, amount):
        if amount > 0:
            self.b += amount
            print(amount, "added. New balance:", self.b)
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > self.b:
            print("Insufficient funds! Withdrawal denied.")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        else:
            self.b -= amount
            print(amount, "withdrawn. New balance:", self.b)



d = Account("Zhansaya", 100)
d.deposit(50)    
d.withdraw(30)   
d.withdraw(200)  
