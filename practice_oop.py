# 1. Student Management System
# Create a Student class with:
# - Instance variables: name, roll_no, marks.
# - Create a constructor to initialize student details.
# - Create a method display_details() to display student information.
# - Create three student objects and display their details.


# class Student():

#     def __init__(self,name,Roll_no,Marks):
#         self.name = name
#         self.Roll_no = Roll_no
#         self.marks = Marks

#     def display(self):
#         print("Student Name :",self.name)
#         print("Roll_No :",self.Roll_no)
#         print("Marks :",self.marks)

# S1 = Student("Om",13,90)
# S1.display()
# print("-------------------------")


# S2 = Student("Ketan",28,95)
# S2.display()
# print("-------------------------")

# S3 = Student("Rohan",12,85)
# S3.display()



# 2. Bank Account – Encapsulation
# Create a BankAccount class with:
# - Private variable __balance.
# - Constructor to initialize account holder name and balance.
# - Create deposit() method to add money.
# - Create withdraw() method to withdraw money.
# - Create display_balance() method.
# - Do not allow withdrawal if the amount exceeds the available balance.    


# class BankAccount():

#     def __init__(self,holder_name,balance,pin):
#         self.name = holder_name
#         self.__balance = balance
#         self.__pin = pin

        
#     def set_deposite(self,D_amount):
#         self.D_amount = D_amount
#         self.__balance += self.D_amount

#     def set_withdraw(self,W_amount,W_pin):

#         self.W_amount = W_amount
#         self.pin = W_pin
#         if self.__pin == W_pin:
            
    
#             if self.__balance >= W_amount:
#                 print("Withdrawal succssesFully")

#             else :
#                 print("Invalid Balance")

#         else:
#             print("Incorrect Pin")   

#     def get_displayBalance(self):

#         print("Account holder Name :",self.name)
#         print("Balance :",self.__balance)

        

# B = BankAccount("OmGore",50000,2003)


# B.set_deposite(10000)

# B.set_withdraw(20000,2003)

# B.get_displayBalance()




# 3. Employee Salary – Inheritance
# Create a parent class Employee with:
# - Variables: name, employee_id, salary.
# - Method display_employee().
# Create a child class Manager with:
# - Additional variable department.
# - Method display_manager().
# Use inheritance to access the parent class properties and methods.


# class Employee():

#     def __init__(self,name,empID,salary):
#         self.name = name
#         self.empID = empID
#         self.salary = salary

#     def display(self):
       
#         print("Employee Name :",self.name)
#         print("Employee Id :",self.empID)
#         print("Employee Salary :",self.salary)    

    

# class Manager(Employee):

#     def __init__(self, name, empID, salary,department):
#         super().__init__(name, empID, salary)
#         self.department = department
    
#     def display(self):
#         print("Manager Details")
#         super().display()
#         print("Employee Department :",self.department)


# M = Manager("Om",101,45000,"software")

# M.display()


# class Employee():

#     def details(self,name,empID,salary):
#         self.name = name
#         self.empID = empID
#         self.salary = salary

#     def display(self):
       
#         print("Employee Name :",self.name)
#         print("Employee Id :",self.empID)
#         print("Employee Salary :",self.salary)    

    

# class Manager(Employee):

#     def details(self, name, empID, salary,department):
#         self.name = name
#         self.empID = empID
#         self.salary = salary
#         self.department = department
    
#     def display(self):
#         super().display()
#         print("Department :",self.department)


# M = Manager()
# M.details("Om",101,50000,"software")
# M.display()


# 4. Payment System – Polymorphism
# Create three classes:
# - CreditCard
# - UPI
# - NetBanking
# Each class should have a method called payment().

# Implement the method differently in each class to display the respective payment method.

# Call the same method using different objects.


# class Bank():

#     def payment(self):
#         pass



# class Creditcard(Bank):

#     def payment(self,cardtype,accounttype,pin):
#         self.ctype = cardtype
#         self.AType = accounttype
#         self.pin = pin

    
#         print("Card Type :",self.ctype)
#         print("Account Type :",self.AType)
#         print("Pin :",self.pin)
#         print("---------------")


# class UPI(Bank):

#     def payment(self,app_Name,login_with,pin):
#         self.app = app_Name
#         self.login = login_with
#         self.pin = pin

    
#         print("App Use :", self.app)
#         print("Login With :",self.login )
#         print("pin :",self.pin)
#         print("-----------------")


# class NetBanking(Bank):

#     def payment(self,bankName,pin):
#         self.Bname = bankName
#         self.pin = pin

   
#         print("Bank Name :",self.Bname)
#         print("Pin :",self.pin)    

        
# C = Creditcard()
# C.payment("Credit Card","saving",2345)


# U = UPI()
# U.payment("Google pay","emailId",2345)


# N = NetBanking()
# N.payment("SBI",2345)



# 5. Vehicle Management – Method Overriding
# Create a parent class Vehicle with a method start().

# Create three child classes:
# - Car
# - Bike
# - Bus
# Override the start() method in each child class with different messages.
# Create objects and call the methods.


# class Vehicle():

#     def start(self):
#         pass

# class Car(Vehicle):

#     def start(self):
#         print("Car start using button")

#         print("--------------------------")

# class Bike(Vehicle):

#     def start(self):
#         print("Bike start using Key")

#         print("---------------------------")

# class Bus(Vehicle):

#     def start(self):
#         print("Truck Start using Key and Button")


# C = Car()
# B = Bike()
# Bu = Bus()

# C.start()
# B.start()
# Bu.start()


# 6. Shape Calculator – Abstraction
# Create an abstract class Shape using the ABC module.

# Requirements:
# - Create an abstract method calculate_area().
# - Create a child class Rectangle.
# - Create a child class Circle.
# - Implement calculate_area() differently in both child classes.
# - Create objects and calculate their areas.
                    

# from abc import ABC, abstractmethod

# class Shape(ABC):

#     @abstractmethod
#     def calculate_area(self):
#         pass

# class Rectangle(Shape):

#     def calculate_area(self,length,width):
#         self.length = length
#         self.width = width

#         print("Area of Rectangle :",self.length * self.width)

#         print("----------------------------------------------")

# class Circle(Shape):

#     def calculate_area(self,Radius):
#         self.radius = Radius

#         print("Area of Circle :",3.14 * self.radius * self.radius)


# R = Rectangle()
# C = Circle()

# R.calculate_area(5,10)
# C.calculate_area(8)


# 7. Library Management – Constructor and Methods
# Create a Book class with:
# - Instance variables: book_name, author, price.
# - Constructor to initialize book details.
# - Method display_book().
# - Method apply_discount(discount) to reduce the book price.
# Create three book objects and demonstrate all methods.                



# class Book:

#     def __init__(self,bookname,author,price):
#         self.bookname = bookname
#         self.author = author
#         self.price = price

#     def display(self):
#         print("BookName :",self.bookname)
#         print("Author Name :",self.author)
#         print("Price :",self.price)


#     def calculate_discount(self,discount):

#         Discount = self.price * discount

#         D_Book = Discount / 100

#         self.discount = discount
        
#         print("Discount Rate :",self.discount,"%")
#         return D_Book

        


# B = Book("Shyam Chi Aai","Sane Guruji",1000)
# B.display()
# print("Price After Discount",B.calculate_discount(5))    

        
# 8. Hospital Management – Multilevel Inheritance
# Create three classes:
# - Person: Store name and age.
# - Doctor: Inherit from Person and add specialization.
# - Surgeon: Inherit from Doctor and add operation experience.
# Display all information using methods.

# class Person():

#     def details(self,name,age):
#         self.name = name
#         self.age = age


# class Doctor(Person):

#     def details(self, name, age,specialization):
#         self.name = name
#         self.age = age
#         self.specialization = specialization

#     def display(self):
#         print("Dotor's Name :",self.name)
#         print("Age :",self.age)
#         print("Specialization :",self.specialization)    

# class Surgeon(Doctor):

#     def details(self,experience):
#         self.experience = experience


#     def display(self):
        
#         print("Operation Experience :",self.experience,"yrs")


# D = Doctor()
# S = Surgeon()

# D.details("Mohan",45,"Brain Specialist")
# S.details(10)
# D.display()
# S.display()


# 9. Employee Access – Encapsulation and Inheritance
# Create a parent class Employee with:
# - Private variable __salary.
# - Constructor to initialize employee details.
# - Method get_salary() to access salary.
# - Method set_salary() to update salary with validation.
# Create a child class Developer that inherits from Employee and adds a programming language variable.
# Display developer information and salary.


# class Employee:

#     def __init__(self,salary):
#         self.__salary = salary

#     def get_salary(self):
#         print("Old salary :",self.__salary)  

# class Developer(Employee):

#     def set_details(self,name,age,salary):
#         self.name = name
#         self.age = age
#         self.__salary = salary

#     def get_display(self):
#         print("Developer Name :",self.name)
#         print("Age :",self.age)
#         print("New salary :",self.__salary)


# D = Developer(30000)
# D.get_salary()

# D.set_details("Om",23,45000)
# D.get_display()            

            

# 10. Food Ordering System – All-in-One OOP
# Create an abstract class FoodOrder.

# Requirements:
# 1. Create an abstract method calculate_bill().
# 2. Create a child class PizzaOrder.
# 3. Create a child class BurgerOrder.
# 4. Use constructors to initialize food quantity and price.
# 5. Implement calculate_bill() differently in both child classes.
# 6. Use encapsulation for the order quantity.
# 7. Create objects for both food types.
# 8. Display the final bill.


# from abc import ABC, abstractmethod

# class FoodOrder(ABC):

#     @abstractmethod
#     def calculate_bill(self):
#         pass

# class PizzaOrder(FoodOrder):

#     def __init__(self,quantity,price):
#         self.__quantity = quantity
#         self.price = price

#         print("Pizza Price :",self.price)

#     def get_quantity(self):
#         print("Pizza Quantity :",self.__quantity)

#     def calculate_bill(self):
#         self.Pizza_Bill = self.price * self.__quantity 

#         return self.Pizza_Bill




# class BurgerOrder(FoodOrder):

#     def __init__(self,quantity,price):
#         self.__quantity = quantity
#         self.price = price

#         print("Burger Price :",self.price)

#     def get_quantity(self):
#         print("Burger Quantity :",self.__quantity)    


#     def calculate_bill(self):
#         self.Burger_Bill = self.price * self.__quantity 
        
#         return self.Burger_Bill

# def display(Pizza_bill,Burger_bill):
#     print("Final Bill :", Pizza_bill + Burger_bill)




# P = PizzaOrder(3,600)
# B = BurgerOrder(2,400)


# P.get_quantity()
# P_bill = P.calculate_bill()

# B.get_quantity()
# B_bill = B.calculate_bill()

# display(P_bill,B_bill)






                
            

    