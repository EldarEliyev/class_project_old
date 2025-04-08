from datetime import date
class Customer:
    def __init__(self, name, customer_id:id, accounts:list):
        self.name = name
        self.customer_id = customer_id
        self.accounts = accounts

    def add_account(self, account):
        self.accounts.append(account)
        return self.accounts
    
    def remove_account(self, account):
        if account in self.accounts:
            return self.accounts.remove(account)
        else:
            return "No account"


class BankAccount:
    def __init__(self, account_number, balance, account_type, owner):
        self.account_number = account_number
        self.balance = balance
        self.account_type = account_type
        self.owner = owner

    def deposit(self, amount):
        self.balance += amount
        return self.balance
    
    def withdraw(self, amount):
        if self.balance <=0:
            return "No withdraw"
        else:
            self.balance -= amount
            return self.balance
    
    def check_balance(self):
        if self.balance == 0:
            return "No balance"
        else:
            return f"Show balance is: {self.balance}"
        
    def transfer( self, amount, target_amount):
        if self.balance >= amount:
            self.balance -= amount
            target_amount.balance += amount
            return f"Transferred {amount} to {target_amount.owner}. New balance: {self.balance}"
        else:
            return "Insufficient funds"

class Transaction:
    def __init__(self, from_account, to_account, amount, transaction_date):
        self.from_account = from_account
        self.to_account = to_account
        self.amount = amount
        self.transaction_date = transaction_date

    def execute_transaction(self):
      if self.from_account.balance >= self.amount:
            self.from_account.balance -= self.amount
            self.to_account.balance += self.amount
            return f"Transferred {self.amount} from {self.from_account.owner} to {self.to_account.owner}. New balances - {self.from_account.owner}: {self.from_account.balance}, {self.to_account.owner}: {self.to_account.balance}"
      else:
          return "No transferred"
      
    def get_transaction_details(self):
        return f"From account: {self.from_account}. To account : {self.to_account}. Amount: {self.amount}. Transaction Date: {self.transaction_date}"
    
class Bank:
    def __init__(self, bank_name, branches:list, accounts:list):
        self.bank_name = bank_name
        self.branches = branches
        self.accounts = accounts

    def add_account(self, account):
        self.accounts.append(account)
        return self.accounts
    
    def remove_account(self, account_number):
        if account_number in self.accounts:
            self.accounts.remove(account_number)
            return self.accounts
        else:
            return "No account"
        
    def get_account(self, account_number):
        for account in self.accounts:
            if account.account_number == account_number:
                return account
            return "Account not found"
        
acc1 = BankAccount(account_number=101, balance=1000, account_type="Savings", owner="Eldar")
acc2 = BankAccount(account_number=102, balance=2000, account_type="Checking", owner="Ali")

customer1 = Customer(name="Eldar", customer_id=1, accounts=[acc1])
customer2 = Customer(name="Ali", customer_id=2, accounts=[acc2])

bank = Bank(bank_name="ChatGPT Bank", branches=["Main Branch"], accounts=[acc1, acc2])

found_account = bank.get_account(101)
print(found_account.owner)

transaction = Transaction(from_account=acc1, to_account=acc2, amount=300, transaction_date=date.today())
print(transaction.execute_transaction())

acc3 = BankAccount(account_number=103, balance=500, account_type="Savings", owner="Eldar")
customer1.add_account(acc3)

bank.add_account(acc3)
print(acc1.check_balance())
print(acc2.check_balance())