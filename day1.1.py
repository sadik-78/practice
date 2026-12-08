class markcalculated:
    def __init__(self,phy,chem,math):
        self.phy = phy
        self.chem= chem
        self.math=math

    @property
    def number(self):
        return str(self.phy+self.chem+self.math) + "mark in 3 subject"

    @property
    def calculate(self):
        return str((self.phy + self.chem + self.math)/3) +"%"
    


p1= markcalculated(98,45,78)
print(p1.number)
print(p1.calculate)