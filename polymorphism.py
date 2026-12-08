class number:
    def __init__(self,real,img):
        self.real= real
        self.img= img

    def show(self):
        print(self.real, "i +", self.img, "j")

    def add(self,num1):
        newReal= self.real + num1.real
        newImg= self.img + num1.img
        return number(newReal,newImg)
        
p1=number(3,5)
p1.show()

p2=number(2,7)
p2.show()

p3 = p1.add(p2)
p3.show()
