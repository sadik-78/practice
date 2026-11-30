class car:
    def __init__(self,name):
        self.name=name

class cars(car):
    def __init__(self,name,types):
        super().__init__(name)
        self.types= types

class version(cars):
    def __init__(self,name,types, versions):
        super().__init__(name,types)
        self.versions = versions

    def display(self):
        print(f"car name: {self.name}")
        print(f"car type: {self.types}")
        print(f"car version: {self.versions}")

c1=car("BMW")
c2=cars("BMW","DIESEL")
c3=version("BMW","DIESEL","2026")
c3.display()