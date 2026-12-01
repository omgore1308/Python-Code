
# Create a program that accepts student marks from the user and displays them. Handle the exception if 
# the user enters a string instead of a number.

# try:
#  stu_marks = int("maths")
#  print("Student marks:",stu_marks)

# except ValueError:
#  print("Invalid Datatype")
 

# Create a program that accepts two numbers from the user and performs division. Handle the exception 
# if the user enters zero as the second number.



# a = int(input("Student numbers : "))

# b = int(input("2nd number : "))

# try:
  
#   result = a / b
#   print("Result",result)
  

# except ZeroDivisionError:
#   print("Not possible in python")
  

# Create a program that accepts a password from the user. If the password contains fewer than 8 characters,
# raise a ValueError and display an appropriate message.




# try:
#    password = input("Enter the password : ")

#    if len(password) < 8:
#       raise ValueError("Password required 8 characters") 

#    else:
#        print("Password Accepted")

# except ValueError as e:
#    print("ValueError :", e)   



# Create a list containing 5 student names. Accept an index number from the user and
# display the student name at that index. Handle the exception if the index is out of range.

# try:

#     L = ["John","Don","Orry","Disco","Man"]

#     index = int(input("Enter the index number : "))

#     print("Student Name :",L[index])

# except IndexError:
#     print("Index Number out of range ")


# Create a shopping cart program that accepts a product price and quantity. 
# Calculate the total bill. Handle exceptions if the user enters invalid values or a negative price
# or quantity.

# try:

#   price = int(input("Enter the product price : "))
#   quantity = int(input("Enter the Quantity :"))

#   if price < 0 or quantity < 0:
#     raise ValueError("Price and Quantity never be zero")

#   else:
#     print("Product Price :",price)
#     print("Quantuty :",quantity)
#     print("Total Bill :",price * quantity) 

# except ValueError as e:
#   print("ValueError :",e)
  
       


