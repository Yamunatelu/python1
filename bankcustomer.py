class Account:
     def __init__(self,name,balance):
        self.name=name
        self.balance=balance
        self.Accountnumber="123456"
        self.__pin=1234

class SavingsAccount(Account):
    def __init__(self,name,balance,pin):
        self.name=name
        self.balance=balance
        pin=1234
    def check_balance(self):
        entered_pin=int(input())
        if entered_pin==pin:
            print("show balance")
        elif entered_pin!=pin:
            print("incorrect_pin")
        else:
            print("account_frozen")

    
    
        

    def withdraw_funds(self):
        if entered_pin==pin:
            return pin_active
        if amount<=avaliable_balance:


    def deposit_funds(self):
        if entered_pin==pin:
            if return true:
                balance=+amount

    def ATM_Card_requests(self):
        pass
    def cheque_Book_requests(self):
        pass
    def freeze_Account(self):
        pass
    def unfreeze_Account(self):
        pass
    
    
    def withdraw_with_overdraft(self):
        pass
    def requests_loan(self):
        pass
    

    
class SavingsAccount(Account):
    def __init__(self,name,balance,pin):
        self.name=name
        self.balance=balance
        pin=1234
class BusinessAccount(Account):
     def __init__(self,balance,balance_limit=1000):
        super().__init__(balance)
        self.balance_limit=balance_limit
   
class Account_tests(Account):



