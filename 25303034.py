class car:
    def __init__(self,name,colour,version):
        self.name =name
        self.colour = colour
        self.version = version

    def start(self):
        print(f"loading.... {self.name}")


    def go(self):
        print(f"start your car {self.name}")

class car_model(car):
    def __init__(self,name,colour,version,model_name,brand,release_date):
        self.name =name
        self.colour = colour
        self.version = version
        self.model_name =model_name
        self.brand=brand
        self.release_date = release_date

    def display(self):
        print(f"car name is: {self.name}.")
        print(f"car colour: {self.colour}.")
        print(f"car version: {self.version}.")
        print(f"car model: {self.model_name}.")
        print(f"car brand: {self.brand}.")
        print(f"car release date: {self.release_date}.")

c1=car("BMW","BLACK","LATEST 2026 VERSION")
C2=car_model("BMW","BLACK","LATEST 2026 VERSION","BMW M5","BMW","OCTOBER 27 2026")
C2.start()
C2.go()
C2.display()