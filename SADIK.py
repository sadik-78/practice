class bankaccount:
    def __init__(self,acc_num,balance):
        self.acc_num=acc_num
        self.balance= balance
        
    def debite(self,ammount):
        self.ammount= ammount
        self.balance -= self.ammount
        print(f"ACCOUNT NUMBER IS: {self.acc_num}")
        print(f"balance is update! You have withdrow : {self.balance}tk.Now your balance is:{self.balance}")

    def cradit(self,ammount):
        self.ammount= ammount
        self.balance += ammount
        print(f"ACCOUNT NUMBER IS: {self.acc_num}")
        print(f"balance is update! You have deposite: {self.balance}tk.Now your balance is:{self.balance}")

    def display(self):
        return self.balance

c1=bankaccount("165482",90000)
c1.debite(40000)
c1.cradit(50000)

