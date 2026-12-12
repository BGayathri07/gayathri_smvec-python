class bankaccount:
    def __init(self):
         self.acc_no=int(input())
         self.acc_name=input()
         self.balance=int(input())
    def deposit(self,amount):
         self.balance +=amount
         print("deposit",amount)
    def withdraw(self,amount):
        if amount <=self.balance:
            self.balance -= amount
            print("withdraw:",amount)
        else:
            print("Insufficient balance")
    def display_balance(self):
        print("Final balance:",self.balance)
obj = bankaccount()
n=int(input())
for i in range(n):
    transaction =input().split()
    choice = transaction[0]
    amount = int(transaction[1])

    if choice=='D':
        obj.deposit(amount)
    elif choice=='W':
        obj.withdraw(amount)
print("account no:",obj.acc_no)
print("account holder:",obj.acc_name)
obj.display_balance()
    

   
    
