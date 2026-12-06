# 1. Student Management System
# Create a student management application.

# Requirements:
# - Create a Student class.
# - Store student ID, name, age and marks.
# - Add new students.
# - Display all students.
# - Search students by ID.
# - Find the student with the highest marks.
# - Calculate the average marks.
# Data types: List, Dictionary.





# class Student:

#     def __init__(self):
#         self.students = []

#     def add_students(self):

#         id = int(input("Enter the Id :"))
#         name = input("Enter the Name :")
#         age = int(input("Enter Age :"))
#         marks = int(input("Enter Marks :"))

#         Details = {
#             "Id": id,
#             "Name": name,
#             "Age": age,
#             "marks": marks
#         }

#         self.students.append(Details)

#         print("Student Added Successfully !")
#         print("-----------------------------")

#     def display_students(self):

#        print("Total Students :", len(self.students))

#        if len(self.students) == 0:
#           print("No Students Record Found!")

#        else:
#           for i in self.students:

#             print("-----------------------")
#             print("Students Id :", i["Id"])
#             print("Students Name :", i["Name"])
#             print("Age :", i["Age"])
#             print("Marks :", i["marks"])
#             print("-----------------------")
#     def search_students(self):

#         search_id = int(input("Enter your Id :"))

#         for i in self.students:

#             if i["Id"] == search_id:

#                 print("Student Found")
#                 print("Student Name :", i["Name"])
#                 print("Age :", i["Age"])
#                 print("Marks :", i["marks"])
#                 return

#         print("Student Not Found")

#     def highest_marks(self):

#         if len(self.students) == 0:
#             print("Record not found")

#         else:
#             highest = self.students[0]

#             for i in self.students:

#                 if i["marks"] > highest["marks"]:
#                     highest = i

#             print("Student with highest marks!")
#             print("Student Name :", highest["Name"])
#             print("Students Marks :", highest["marks"])

#     def average_marks(self):

#         if len(self.students) == 0:
#             print("Student record not found!")

#         else:
#             total = 0

#             for i in self.students:
#                 total = total + i["marks"]

#             average = total / len(self.students)

#             print("Average Marks :", average)


# s = Student()

# while True:

#     print("\n===== STUDENT MANAGEMENT SYSTEM =====")
#     print("1. Add Student")
#     print("2. Display All Students")
#     print("3. Search Student by ID")
#     print("4. Find Highest Marks")
#     print("5. Calculate Average Marks")
#     print("6. Exit")

#     choice = int(input("Enter Your Choice :"))

#     if choice == 1:
#         s.add_students()

#     elif choice == 2:
#         s.display_students()

#     elif choice == 3:
#         s.search_students()

#     elif choice == 4:
#         s.highest_marks()

#     elif choice == 5:
#         s.average_marks()

#     elif choice == 6:
#         print("Thank You!")
#         break

#     else:
#         print("Invalid Choice!")



# 2. Bank Management System
# Create a simple banking application.

# Requirements:
# - Create an Account class.
# - Create an account with account number, name and balance.
# - Deposit money.
# - Withdraw money.
# - Check balance.
# - Display transaction history.
# - Prevent withdrawal if the balance is insufficient.
# Data types: List, Dictionary, Tuple.




# class Account():

#     def __init__(self):
#         self.accounts = []
#         self.history  = []
        
    
#     def create_account(self):

#         acc_no = int(input("Enter the Account No :"))
#         name = input("Enter the Name :")
#         balance = int(input("Enter the balance :"))

#         Details = { 
#             "account_no" : acc_no,
#             "Name" : name,
#             "Balance" : balance

#         }

#         self.accounts.append(Details)

#         print("Added Successfully !")
#         print("---------------------")

#     def deposite_money(self):

#         acc_no = int(input("Enter the Account no :"))
        
#         for i in self.accounts:
#             if i["account_no"] == acc_no:
#                 amount = int(input("Enter the Deposite Amount :"))

#                 if amount > 0:
#                     i["Balance"] = i["Balance"] + amount

#                     transaction = (acc_no , "Deposite" ,amount)

#                     self.history.append(transaction)

#                     print("Amount Deposited successfully! ")
#                     print("Available Balance :",i["Balance"])
#                     print("---------------------------------")


#                 else :
#                     print("Invalid deposite Amount")    


#     def withdraw_money(self):

#         acc_no = int(input("Enter Account No :"))
        
#         for i in self.accounts:
#             if i["account_no"] == acc_no:
#                 amount = int(input("Enter Withdraw Amount :"))

#                 if amount < 0:
#                     print("Invalid withdraw amount")

#                 elif amount <= i["Balance"]:
#                     i["Balance"] = i["Balance"] - amount


#                 transaction = (acc_no,"withdraw :",amount) 
#                 self.history.append(transaction) 

#                 print("Amount Withdraw successfully! ")
#                 print("Remaining Amount :",i["Balance"]) 


#             else:
#                 print("Insufficient Balance")


#     def check_balance(self):

#         acc_no = int(input("Enter account No :"))

#         for i in self.accounts:
#             if i["account_no"]  == acc_no:


#                 print("Account Holder Name :",i["Name"])  
#                 print("Account No :",i["account_no"])
#                 print("Balance :",i["Balance"]) 
#                 return


#             else:
#                 print("Account No Not Found")


#     def transaction_history(self):

#         if len(self.history) == 0:
#             print("Transaction history not found!")

#         else:
#             for i in self.history:

#                 print("Account No:",i[0])  
#                 print("Account Name:",i[1])
#                 print("Balance :",i[2]) 
#                 print("--------------------------")


# A = Account()


# while True:

#     print("\n===== BANK MANAGEMENT SYSTEM =====")
#     print("1.create Account")
#     print("2.Deposite Amount")
#     print("3.Withdraw Amount")
#     print("4.Check Balance")
#     print("5.Trasaction History")

#     choice = int(input("Enter the number :"))

#     if choice == 1:
#         A.create_account()

#     elif choice == 2:
#         A.deposite_money()

#     elif choice == 3:
#         A.withdraw_money()

#     elif choice == 4:
#         A.check_balance()

#     elif choice == 5:
#         A.transaction_history()  


#     elif choice == 6:
#         print("Thank you for Banking with us")    


#     else:
#         print("Invalid Chioce!")                  
                  


# 3. Library Management System
# Requirements:
# - Create a Book class.
# - Add new books.
# - Display available books.
# - Issue a book.
# - Return a book.
# - Search books by author or title.
# - Count available and issued books.
# Data types: List, Set, Dictionary.



# class Book:

#     def __init__(self):
#         self.books = []
#         self.book_ids = set()

#     def add_books(self):

#         book_id = int(input("Enter Book ID :"))
#         title = input("Enter Book Title :")
#         author = input("Enter Author Name :")

#         if book_id in self.book_ids:
#             print("Book ID Already Exists!")

#         else:

#             book = {
#                 "Book_ID": book_id,
#                 "Title": title,
#                 "Author": author,
#                 "Status": "Available"
#             }

#             self.books.append(book)
#             self.book_ids.add(book_id)

#             print("Book Added Successfully!")
#             print("-----------------------------")

#     def display_books(self):

#         if len(self.books) == 0:
#             print("No Books Found!")

#         else:

#             for i in self.books:

#                 print("Book ID :", i["Book_ID"])
#                 print("Book Title :", i["Title"])
#                 print("Author Name :", i["Author"])
#                 print("Status :", i["Status"])
#                 print("-----------------------------")

#     def issue_book(self):

#         book_id = int(input("Enter Book ID to Issue :"))

#         for i in self.books:

#             if i["Book_ID"] == book_id:

#                 if i["Status"] == "Available":

#                     i["Status"] = "Issued"

#                     print("Book Issued Successfully!")
#                     print("Book Name :", i["Title"])

#                 else:
#                     print("Book Already Issued!")

#                 return

#         print("Book Not Found!")

#     def return_book(self):

#         book_id = int(input("Enter Book ID to Return :"))

#         for i in self.books:

#             if i["Book_ID"] == book_id:

#                 if i["Status"] == "Issued":

#                     i["Status"] = "Available"

#                     print("Book Returned Successfully!")
#                     print("Book Name :", i["Title"])

#                 else:
#                     print("Book Is Already Available!")

#                 return

#         print("Book Not Found!")


#     def search_books(self):

#         search = input("Enter book Title or Author name ")

#         for i in self.books:
#             if search.lower() in i["Title"].lower() or search.lower() in i["Author"].lower():

#                 print("Book Found !")
#                 print("Book Id :",i["Book_ID"])
#                 print("Book Title :",i["Title"])
#                 print("Author Name :",i["Author"])
#                 print("Status :",i["Status"])

#                 found = True

#         if found == False:
#             print("Book Not Found !")


#     def count_books(self):

#         available = 0
#         issued = 0

#         for i in self.books:

#             if i["Status"] == "Available":
#                 available += 1

#             if i["Status"] == "Issued":
#                 issued += 1

#         print("Total Books :",len(self.books))
#         print("Available Books :",available)
#         print("Issued Books :",issued)


# B = Book()

# while True:

#     print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
#     print("1. Add New Book")
#     print("2. Display All Books")
#     print("3. Issue Book")
#     print("4. Return Book")
#     print("5. Search Book")
#     print("6. Count Available and Issued Books")
#     print("7. Exit")


#     choice = int(input("Enter the number :"))

#     if choice == 1:
#         B.add_books()

#     elif choice == 2:
#         B.display_books()

#     elif choice == 3:
#         B.issue_book()

#     elif choice == 4:
#         B.return_book()

#     elif choice == 5:
#         B.search_books()

#     elif choice == 6:
#         B.count_books()   




# 4. Employee Management System
# Requirements:
# - Create an Employee class.
# - Store employee ID, name, department and salary.
# - Add employees.
# - Search employees by ID.
# - Display employees department-wise.
# - Find the highest-paid employee.
# - Calculate average salary.
# Data types: List, Dictionary.


# class Employee():

#     def __init__(self):
#         self.employees = []

#     def add_employee(self):
#         emp_id = int(input("Enter Employee Id :"))
#         emp_name = input("Enter the Name of Employee :")
#         department = input("Enter the department :")
#         salary = float(input("Salary :"))

        
#         employee = {
#             "id" : emp_id,
#             "name" : emp_name,
#             "Department" : department,
#             "salary" : salary
#             }

#         self.employees.append(employee)
#         print("Employee Addded Successfully")


#     def search_employee(self):

#         search_id = int(input("enter the  Id :"))

#         for i in self.employees:
#             if i["id"] == search_id:

#                 print("Employee Found")
#                 print("Employee Id :",i["id"])
#                 print("Employee Name :",i["name"])
#                 print("Department :",i["Department"])
#                 print("salary :",i["salary"])


#         print("Employee Not Found")

#     def display_employee(self):

#         search_dept = input("Enter the Department :")

#         for i in self.employees:
#             if i["Department"].lower() == search_dept.lower():
#                 print("Employee Id :",i["id"])
#                 print("Employee Name :",i["name"])
#                 print("Department :",i["Department"])
#                 print("salary :",i["salary"])
#                 print("-------------------------")

#                 found = True

#         if found == False: 
#             print("Employee Not Found")


#     def highest_paid(self):

#         if len(self.employees) == 0:
#             print("Employees Record Not Found")

#         else:
#             highest = self.employees[0]


#             for i in self.employees:
#                 if i["salary"]  > highest["salary"]:
#                     highest = i 

#             print("Highest Paid Employee !")
#             print("Employee Id :",highest["id"])
#             print("Employee Name :",highest["name"])
#             print("Department :",highest["Department"])
#             print("salary :",highest["salary"]) 


#     def average_salary(self):

#         if len(self.employees) == 0:
#             print("Employee Record Not Found! ")

#         else:
#             total = 0

#             for i in self.employees:
            
#                 total = total + i["salary"]

#             average = total / len(self.employees)

#             print("Average Salary :", average)


# e = Employee()

# while True:

#     print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
#     print("1. Add Employee")
#     print("2. Search Employee by ID")
#     print("3. Display Employees Department-wise")
#     print("4. Find Highest Paid Employee")
#     print("5. Calculate Average Salary")
#     print("6. Exit")


#     choice = int(input("Enter the number :"))

#     if choice == 1:
#         e.add_employee()

#     elif choice == 2:
#         e.search_employee()

#     elif choice == 3:
#         e.display_employee()

#     elif choice == 4:
#         e.highest_paid()

#     elif choice == 5:
#         e.average_salary() 

#     elif choice == 6:
#         print("Thank You!")
#         break


#     else:
#         print("Invalid Choice")                   


                


# 5. Shopping Cart Application
# Requirements:
# - Create a Product class.
# - Create a ShoppingCart class.
# - Add products to the cart.
# - Remove products.
# - Update product quantities.
# - Calculate total bill.
# - Apply a 10% discount if the bill exceeds ₹5,000.
# - Generate the final invoice.
# Data types: List, Dictionary, Tuple.




# class Product:

#     def __init__(self, pid, name, price):
#         self.pid = pid
#         self.name = name
#         self.price = price


# class ShoppingCart:

#     def __init__(self):
#         self.cart = []
#         self.products = {}

#     # Add Product
#     def add_product(self, product, qty):

#         self.products[product.pid] = product
#         self.cart.append((product.pid, qty))

#         print("Product Added Successfully!")

#     # Display Products
#     def display_products(self):

#         for pid, qty in self.cart:

#             p = self.products[pid]

#             print("Product ID :", pid)
#             print("Product Name :", p.name)
#             print("Price :", p.price)
#             print("Quantity :", qty)
#             print("------------------")

#     # Remove Product
#     def remove_product(self, pid):

#         for item in self.cart:

#             if item[0] == pid:
#                 self.cart.remove(item)
#                 del self.products[pid]
#                 print("Product Removed!")
#                 return

#         print("Product Not Found!")

#     # Update Quantity
#     def update_quantity(self, pid, qty):

#         for i in range(len(self.cart)):

#             if self.cart[i][0] == pid:
#                 self.cart[i] = (pid, qty)
#                 print("Quantity Updated!")
#                 return

#         print("Product Not Found!")

#     # Calculate Bill
#     def total_bill(self):

#         total = 0

#         for pid, qty in self.cart:

#             p = self.products[pid]

#             total = total + (p.price * qty)

#         return total

#     # Generate Invoice
#     def invoice(self):

#         total = self.total_bill()

#         print("\n----- FINAL INVOICE -----")

#         self.display_products()

#         print("Total Bill :", total)

#         if total > 5000:
#             discount = total * 10 / 100
#         else:
#             discount = 0

#         print("Discount :", discount)
#         print("Final Bill :", total - discount)


# # Main Program

# cart = ShoppingCart()

# p1 = Product(101, "Laptop", 45000)
# p2 = Product(102, "Mouse", 500)
# p3 = Product(103, "Keyboard", 1500)

# cart.add_product(p1, 1)
# cart.add_product(p2, 2)
# cart.add_product(p3, 1)

# cart.display_products()

# cart.update_quantity(102, 3)

# cart.remove_product(103)

# cart.invoice()




# 6. Hospital Management System
# Requirements:
# - Create a Patient class.
# - Store patient ID, name, age and disease.
# - Register new patients.
# - Search patients by ID.
# - Display patients by disease.
# - Create a doctor class.
# - Assign doctors to patients.
# Data types: List, Dictionary, Set.



# class Patient:

#     def __init__(self,pid,name,age,disease):
#         self.pid = pid
#         self.name = name
#         self.age = age
#         self.disease = disease


# class Doctor:

#     def __init__(self,did,name,specialization):

#         self.did = did
#         self.name = name
#         self.specialization = specialization

# class Hospital:

#     def __init__(self):
#         self.patients = []
#         self.doctors = {}
#         self.diseases = set()
#         self.assignments = {}


#     def register__patient(self,patient):

#         self.patients.append(patient)
#         self.diseases.add(patient.disease)

#         print("Paitent Registered Successfully")


#     def add_doctor(self,doctor):

#         self.doctors[doctor.did] = doctor

#         print("Doctor added Successfully! ")



#     def search_patient(self,pid):

#         for p in self.patients:
#             if p.pid == pid:
#                 print("Patient ID :", p.pid)
#                 print("Name :", p.name)
#                 print("Age :", p.age)
#                 print("Disease :", p.disease)
#                 return

#         print("Patient not Found") 



#     def display_patient(self,disease):

#         for p in self.patients:

#             if p.disease.lower() == disease.lower():
                
#                 print("Patient ID :", p.pid)
#                 print("Name :", p.name)
#                 print("Age :", p.age)
#                 print("Disease :", p.disease)
#                 print("-------------------------")



#     def assgin_doctor(self,pid,did):

#         if did in self.doctors:

#             self.assignments[pid] = did

#             print("Doctor Assigned Successfully!")

#         else:
#             print("Doctor Not Found!")



#     def display_assignments(self):

#         for pid,did in self.assignments.items():

#             doctor = self.doctors[did]

#             print("Patient Id :",pid)
#             print("Doctor Name :",doctor.name)
#             print("specialization :",doctor.specialization)


# h = Hospital()

# p1 = Patient(101,"Rohit",26,"Fewer")
# p2 = Patient(102,"mohan",25,"dengu")
# p3 = Patient(103,"john",30,"Typhiod")

# d1 = Doctor(1,"Om","MBBS")
# d2 = Doctor(2,"ketan","BHMS")

# h.register__patient(p1)
# h.register__patient(p2)
# h.register__patient(p3)

# h.add_doctor(d1)
# h.add_doctor(d2)

# print("\n-------------------search patient --------------------")
# h.search_patient(102)

# print("\n------------------patients by disease--------------------")
# h.display_patient("fewer")

# print("\n------------------Assign Doctors -----------------------")
# h.assgin_doctor(101,1)
# h.assgin_doctor(102,2)

# print("\n --------------------------Doctors Assignmets--------------------")
# h.display_assignments()


# print("\n All Diseases :",h.diseases)



# 7. Movie Ticket Booking System
# Requirements:
# - Create a Movie class.
# - Store movie name, available seats and ticket price.
# - Display available seats.
# - Book tickets.
# - Cancel tickets.
# - Calculate total ticket price.
# - Prevent booking if seats are unavailable.
# Data types: List, Dictionary, Set.



# class Movie:

#     def __init__(self, name, seat, price):
#         self.name = name
#         self.seats = seat
#         self.price = price


# class Booking_system:

#     def __init__(self):
#         self.movies = {}
#         self.bookings = []
#         self.booked_movies = set()

    
#     def add_movie(self, movie):

#         self.movies[movie.name] = movie

#         print("Movie Added Successfully!")
#         print("--------------------------")

    
#     def display_seats(self, name):

#         if name in self.movies:

#             movie = self.movies[name]

#             print("Movie Name :", movie.name)
#             print("Available Seats :", movie.seats)

#         else:
#             print("Movie Not Found!")

    
#     def book_tickets(self, name, quantity):

#         if name in self.movies:

#             movie = self.movies[name]

#             if movie.seats >= quantity and quantity > 0:

#                 movie.seats -= quantity

#                 self.bookings.append((name, quantity))
#                 self.booked_movies.add(name)

#                 print("Tickets Booked Successfully!")
#                 print("Total Price :", movie.price * quantity)

#             else:
#                 print("Seats Not Available!")

#         else:
#             print("Movie Not Found!")

    
#     def cancel_tickets(self, name, quantity):

#         for i in range(len(self.bookings)):

#             if self.bookings[i][0] == name:

#                 movie = self.movies[name]

#                 if quantity > 0 and self.bookings[i][1] >= quantity:

#                     movie.seats += quantity

#                     self.bookings[i] = (name, self.bookings[i][1] - quantity)

#                     if self.bookings[i][1] == 0:

#                         self.bookings.remove(self.bookings[i])
#                         self.booked_movies.discard(name)

#                     print("Tickets Cancelled Successfully!")

#                 else:
#                     print("Invalid Quantity!")

#                 return

#         print("Booking Not Found!")




# b = Booking_system()

# m1 = Movie("Kgf", 60, 400)
# m2 = Movie("Pushpa", 40, 300)
# m3 = Movie("Jailer", 50, 250)


# b.add_movie(m1)
# b.add_movie(m2)
# b.add_movie(m3)


# print("\n----- Available Seats -----")
# b.display_seats("Kgf")

# print("\n----- Book Tickets -----")
# b.book_tickets("Kgf", 3)

# print("\n----- Cancel Tickets -----")
# b.cancel_tickets("Kgf", 1)

# print("\n----- Available Seats -----")
# b.display_seats("Kgf")



# 8. Online Examination System
# Requirements:
# - Create a Question class.
# - Store questions and options.
# - Create a Student class.
# - Display questions.
# - Accept student answers.
# - Calculate the final score.
# - Display correct and incorrect answers.
# - Generate the result.
# Data types: List, Tuple, Dictionary.




# class Question:

#     def __init__(self, question, options, answer):
#         self.question = question
#         self.options = options
#         self.answer = answer


# class Student:

#     def __init__(self, name):
#         self.name = name
#         self.answers = []

#     def attempt_exam(self, questions):

#         for i in range(len(questions)):

#             print("\nQuestion", i + 1, ":", questions[i].question)

#             for option in questions[i].options:
#                 print(option)

#             ans = input("Enter Your Answer (A/B/C/D): ").upper()

#             self.answers.append(ans)

#     def generate_result(self, questions):

#         score = 0
#         correct = 0
#         incorrect = 0

#         print("\n========== EXAM RESULT ==========")
#         print("Student Name :", self.name)

#         for i in range(len(questions)):

#             print("\nQuestion :", questions[i].question)
#             print("Your Answer :", self.answers[i])
#             print("Correct Answer :", questions[i].answer)

#             if self.answers[i] == questions[i].answer:

#                 print("Result : Correct")
#                 score += 1
#                 correct += 1

#             else:

#                 print("Result : Incorrect")
#                 incorrect += 1

#         print("\n========== FINAL SCORE ==========")
#         print("Total Questions :", len(questions))
#         print("Correct Answers :", correct)
#         print("Incorrect Answers :", incorrect)
#         print("Final Score :", score, "/", len(questions))

#         percentage = (score / len(questions)) * 100

#         print("Percentage :", percentage, "%")

#         if percentage >= 40:
#             print("Result : PASS")
#         else:
#             print("Result : FAIL")



# questions = [

#     Question(
#         "Which language is used for Python programming?",
#         ("A. Java", "B. Python", "C. C++", "D. PHP"),
#         "B"
#     ),

#     Question(
#         "Which data type is used to store multiple values?",
#         ("A. int", "B. float", "C. list", "D. bool"),
#         "C"
#     ),

#     Question(
#         "Which keyword is used to create a function?",
#         ("A. class", "B. def", "C. return", "D. import"),
#         "B"
#     ),

#     Question(
#         "Which symbol is used for comments in Python?",
#         ("A. //", "B. /*", "C. #", "D. @"),
#         "C"
#     ),

#     Question(
#         "Which method adds an element to a list?",
#         ("A. add()", "B. append()", "C. insert()", "D. extend()"),
#         "B"
#     )
# ]




# question_dict = {}

# for i in range(len(questions)):
#     question_dict[i + 1] = questions[i]




# name = input("Enter Student Name : ")

# s = Student(name)



# print("\n========== ONLINE EXAMINATION ==========")

# s.attempt_exam(questions)



# s.generate_result(questions)



# 9. Contact Book Application
# Requirements:
# - Create a Contact class.
# - Add contact details.
# - Update contact details.
# - Delete contacts.
# - Search contacts by name.
# - Display all contacts.
# - Prevent duplicate mobile numbers.
# Data types: List, Dictionary, Set.



# class Contact:

#     def __init__(self, name, mobile, email):
#         self.name = name
#         self.mobile = mobile
#         self.email = email


# class ContactBook:

#     def __init__(self):
#         self.contacts = []
#         self.contact_dict = {}
#         self.mobile_numbers = set()

    
#     def add_contact(self, name, mobile, email):

#         if mobile in self.mobile_numbers:
#             print("Mobile Number Already Exists!")
#             return

#         c = Contact(name, mobile, email)

#         self.contacts.append(c)
#         self.contact_dict[name] = c
#         self.mobile_numbers.add(mobile)

#         print("Contact Added Successfully!")

    
#     def display_contacts(self):

#         if len(self.contacts) == 0:
#             print("No Contacts Available!")
#             return

#         for c in self.contacts:

#             print("\nName :", c.name)
#             print("Mobile :", c.mobile)
#             print("Email :", c.email)
#             print("----------------------")

    
#     def search_contact(self, name):

#         if name in self.contact_dict:

#             c = self.contact_dict[name]

#             print("\nContact Found!")
#             print("Name :", c.name)
#             print("Mobile :", c.mobile)
#             print("Email :", c.email)

#         else:
#             print("Contact Not Found!")

    
#     def update_contact(self, name, mobile, email):

#         if name in self.contact_dict:

#             c = self.contact_dict[name]

#             if mobile != c.mobile and mobile in self.mobile_numbers:
#                 print("Mobile Number Already Exists!")
#                 return

#             self.mobile_numbers.remove(c.mobile)

#             c.mobile = mobile
#             c.email = email

#             self.mobile_numbers.add(mobile)

#             print("Contact Updated Successfully!")

#         else:
#             print("Contact Not Found!")

    
#     def delete_contact(self, name):

#         if name in self.contact_dict:

#             c = self.contact_dict[name]

#             self.contacts.remove(c)
#             del self.contact_dict[name]
#             self.mobile_numbers.remove(c.mobile)

#             print("Contact Deleted Successfully!")

#         else:
#             print("Contact Not Found!")



# b = ContactBook()

# while True:

#     print("\n===== CONTACT BOOK =====")
#     print("1. Add Contact")
#     print("2. Display All Contacts")
#     print("3. Search Contact")
#     print("4. Update Contact")
#     print("5. Delete Contact")
#     print("6. Exit")

#     choice = int(input("Enter Your Choice : "))

#     if choice == 1:

#         name = input("Enter Name : ")
#         mobile = input("Enter Mobile Number : ")
#         email = input("Enter Email : ")

#         b.add_contact(name, mobile, email)

#     elif choice == 2:

#         b.display_contacts()

#     elif choice == 3:

#         name = input("Enter Name to Search : ")

#         b.search_contact(name)

#     elif choice == 4:

#         name = input("Enter Name to Update : ")
#         mobile = input("Enter New Mobile Number : ")
#         email = input("Enter New Email : ")

#         b.update_contact(name, mobile, email)

#     elif choice == 5:

#         name = input("Enter Name to Delete : ")

#         b.delete_contact(name)

#     elif choice == 6:

#         print("Thank You!")
#         break

#     else:
#         print("Invalid Choice!")




# 10. Restaurant Billing System
# Requirements:
# - Create a Menu class.
# - Store food items and prices.
# - Display the menu.
# - Accept customer orders.
# - Calculate total bill.
# - Apply GST.
# - Generate the final bill.
# Data types: Dictionary, List, Tuple.



# class Menu:

#     def __init__(self, name, price):
#         self.name = name
#         self.price = price


# class Restaurant:

#     def __init__(self):
#         self.menu = {}
#         self.orders = []

#     # Add Food Items
#     def add_items(self, item, price):

#         m = Menu(item, price)

#         self.menu[item] = m

    
#     def display_menu(self):

#         print("\n========== RESTAURANT MENU ==========")

#         for item in self.menu:

#             print(item, ":", self.menu[item].price)

#         print("-------------------------------------")

    
#     def take_order(self, item, quantity):

#         if item in self.menu and quantity > 0:

#             price = self.menu[item].price

#             self.orders.append((item, quantity, price))

#             print("Order Added Successfully!")

#         else:
#             print("Invalid Item or Quantity!")

    
#     def generate_bill(self):

#         total = 0

#         print("\n========== FINAL BILL ==========")

#         print("Item\tQuantity\tPrice\tAmount")

#         for item, quantity, price in self.orders:

#             amount = quantity * price

#             total += amount

#             print(item, "\t", quantity, "\t\t", price, "\t", amount)

#         gst = total * 0.05

#         final_bill = total + gst

#         print("-------------------------------------")
#         print("Total Amount :", total)
#         print("GST (5%) :", gst)
#         print("Final Bill :", final_bill)
#         print("-------------------------------------")




# r = Restaurant()


# r.add_items("Pizza", 200)
# r.add_items("Burger", 100)
# r.add_items("Sandwich", 80)
# r.add_items("Coffee", 50)
# r.add_items("Pasta", 150)


# r.display_menu()


# while True:

#     item = input("\nEnter Food Item (or exit): ").title()

#     if item == "Exit":
#         break

#     quantity = int(input("Enter Quantity : "))

#     r.take_order(item, quantity)


# r.generate_bill()









    





        

        


            






                                                        




        
        



        











    





               
               





        









        