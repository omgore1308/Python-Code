# class CoffeeCup():

#     def drink_Order(self,name,size):
#         self.name = name
#         self.size = size

#     def describe(self):
#         print("Drink Name :",self.name)
#         print("Size :",self.size)

# c = CoffeeCup()
# c.drink_Order("Strawberry Shake","Large")  
# c.describe()          



# class Book():

#     def __init__(self,Title,author):
#         self.title = Title
#         self.author = author
#         self.__ischeckout = False

#         print("Book Title :",self.title)
#         print("Author Name :",self.author)

#     # Setter Method
#     def set_checkout(self,checkout):
#         self.__ischeckout = checkout

#     # Getter Method
#     def get_checkout(self):
#         print("Is Checked Out :",self.__ischeckout)

#     def checkout(self):
#         self.set_checkout(True)
#         print("Book Checked Out Successfully")

#     def return_book(self):
#         self.set_checkout(False)
#         print("Book Returned Successfully")


# B = Book("Shyamchi Aai","Sane Guruji")

# B.get_checkout()

# B.checkout()
# B.get_checkout()

# B.return_book()
# B.get_checkout()




# class PetFeeder():

#     def __init__(self,pet_name):
#         self.name = pet_name
#         self.meals_fed = 1

#         print("Pet Name :",self.name)
#         print("meal :",self.meals_fed)
                    
#     def feed(self):

#         self.meals_fed += 1
#         return self.meals_fed

# P = PetFeeder("Dog") 

# print("Updated Feed Count :",P.feed())
# print("Updated Feed Count :",P.feed())
# print("Updated Feed Count :",P.feed())

        

        
# class Thermostat():

#     def __init__(self,RoomName,temperature):
#         self.roomname = RoomName
#         self.temperature = temperature

#         print("Room Name :",self.roomname)
#         print("Temperature :",self.temperature,"C")

        
#     def raise_temperature(self,amount):
#         self.temperature += amount
#         print(F"Updated Temperature :{self.temperature} C")

#     def lower_temperature(self,amount):
#         self.temperature -= amount
#         print(f"Updated Temperature :{self.temperature} C") 

# T = Thermostat("Guest Room",5) 
# T.raise_temperature(3)
# T.lower_temperature(1)



# class ShopingCart():

#     def __init__(self):
#         self.items = []
        

#         self.count = 0
    
#     def add_items(self,name):
#         self.name = name
#         self.items.append(name)
#         self.count += 1

        
#         return self.count


#     def item_count(self):
#         print("Items Name :",self.items)
#         print("Total Item Count :",self.count)
        


# S = ShopingCart()

# S.add_items("Rice")
# S.add_items("oil")
# S.add_items("soap")
# S.item_count()


      

