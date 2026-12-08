class complex:
    def __init__(self,real,img):
        self.real= real
        self.img= img

    def show(self):
        print(self.real, "i +", self.img, "j")

    def __add__(self,num1): # use dunder function!
        newReal= self.real + num1.real
        newImg= self.img + num1.img
        return complex(newReal,newImg)
        
num1=complex(3,5)
num1.show()

num2=complex(7,8)
num2.show()

num3 = num1 + num2
num3.show()
