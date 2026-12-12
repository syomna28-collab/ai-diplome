from abc import ABC, abstractmethod
class Account(ABC):
    @abstractmethod
    def deposit(self, deposit):
        pass
    @abstractmethod
    def withdraw(self, amount):
        pass
    @abstractmethod
    def display_info(self):
        pass
class banksystem(Account):
    bank_name="Egy Bank"
    total_accounts=0
    def __init__(self,accno,ownerno,balance):
        if banksystem.validate_account_number(accno) is True:
         self.accno=accno
         self.ownerno=ownerno
         self.balance=balance
         banksystem.total_accounts+=1
        else:
           raise ValueError ("invalid account number")
    @staticmethod
    def validate_account_number(accno):
        if len(accno)==10 and accno.isdigit():          
          return True
        else:
            return False
    def display_info(self,):
        print("account number:",self.accno)
        print("owner number:",self.ownerno)
        print("balance:",self.__balance)
    @property
    def balance(self,):
        return self.__balance
    @balance.setter
    def balance(self,newBalance):

        if newBalance>=0:
            self.__balance=newBalance
        else:
          print("you can't add negative amount") 
          raise ValueError("invalid")
            
    def deposit(self,deposit):
        if deposit>0:
         self.__balance+=deposit
         print("Total balance:", self.__balance)
         print("successful transactions")
         
        else:
            print("unsuccessful transaction")
            raise ValueError("invalid")
        
    def withdraw(self,withdraw_amount):
        if withdraw_amount<self.__balance:
           self.__balance-=withdraw_amount
           print("Total balance:", self.__balance)
           print(" successful transactions")
        else:
            print("unsuccessful transaction") 
            raise ValueError("invalid")
    @classmethod
    def change_bank_name(cls,new_name):
       cls.bank_name=new_name
    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts
    
b1 = banksystem("1234567890", "yomna salah", 5000)
b1.display_info()
print("depositing 1000 EGP")
b1.deposit(1000)
print(b1.balance)
print("Withdrawing 1500 EGP")   
b1.withdraw(1500)   
print(b1.balance) 
try:
    print("Withdrawing 7000 EGP")
    b1.withdraw(7000)
except ValueError as e:
    print("Withdrawal failed:", e)
print(b1.balance) 
b2 = banksystem("1234558891", "yomna", 3000)
b3 = banksystem("1234567892", "yoyo", 7000)
b2.display_info()
b3.display_info()
try: 
    b4 = banksystem("1234567893", "Sara", -500)
except ValueError as e:
    print("Account creation failed:", e)
  
try:
    b5 = banksystem("12345", "Ali", 1000)
except ValueError as e:
    print("Account creation failed:", e)
try:
    b2.deposit(-500)
except ValueError as e:
    print("Deposit failed:", e)
try:
    b3.balance = -1000
except ValueError as e:
    print("Invalid balance:", e)
banksystem.change_bank_name("Bank Masr")
print("New Bank Name:", banksystem.bank_name)
print("Total Accounts:", banksystem.get_total_accounts())



