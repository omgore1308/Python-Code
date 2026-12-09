class Car():

    def details(self):
        self.company = "Toyota"
        self.Name = "Fortuner"
        self.colour = "Black"

    def display(self):
        print("Car Company Name :",self.company)
        print("Car Name :",self.Name)
        print("colour :",self.colour)

        
c = Car()
c.details()
c.display()