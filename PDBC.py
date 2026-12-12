
# import mysql.connector

# con = mysql.connector.connect(
#     host = "localhost",
#     username = "root",
#     password = "root",
#     database = "python"
# )

# cur = con.cursor()
# query = "UPDATE Employee set city = %s WHERE EmpId = %s"
# data = ('Thane',104)
# cur.execute(query,data)
# con.commit()
# print("Inserted....!")
# cur.close()
# con.close()


# import mysql.connector
# class EmployeeInfo:

#     con = mysql.connector.connect(
#         host = "localhost",
#         username = "root",
#         password = "root",
#         database = "python"

#     )

#     def insert(self):
#         cur = self.con.cursor()
#         cur.execute("insert into employee(EmpId,Name,city,age)values(%s,%s,%s,%s)",(110,'karan','Nagpur',25))
#         self.con.commit()
#         print("Inserted........")
#         cur.close()
#         self.con.close()

#     def delete(self):
#         cur = self.con.cursor()
#         cur.execute("delete from employee where empid = %s",(110,))
#         self.con.commit()
#         print("Deleted........")
#         cur.close()
#         self.con.close()


#     def update(self):
#         cur = self.con.cursor()
#         cur.execute("update employee set city = %s, age = %s where EmpId = %s",('Nagpur',24,104))
#         self.con.commit()
#         print("Updated........")
#         cur.close()
#         self.con.close()


#     def getall(self):
#         cur = self.con.cursor()
#         cur.execute("select * from employee")
#         #self.con.commit()
#         record = cur.fetchall()


#         for r in record:
#             print(r)

        

# emp = EmployeeInfo()
# # emp.insert() 
# # emp.delete()   
# # emp.update()
# emp.getall()



# import mysql.connector
# class EmployeeInfo:

#      con = mysql.connector.connect(
#         host = "localhost",
#         username = "root",
#         password = "root",
#         database = "python"
#         )

#      def insert(self,EmpId,Name,city,age):
#         self.EmpId = EmpId
#         self.Name = Name
#         self.city = city
#         self.age = age
#         cur = self.con.cursor()
#         cur.execute("Insert into employee(EmpId,Name,city,age)values(%s,%s,%s,%s)",(self.EmpId,self.Name,self.city,self.age))
#         self.con.commit()
#         print("inserted.........")
#         cur.close()
#         self.con.close()


#      def delete(self,EmpId):
#         self.EmpId = EmpId
        
#         cur = self.con.cursor()
#         cur.execute("DELETE from employee WHERE EmpId = %s",(self.EmpId,))
#         self.con.commit()
#         print("Deleted.........")
#         cur.close()
#         self.con.close()



#      def update(self,city,age,Empid):
#         self.city = city
#         self.age = age
#         self.empid = Empid
             
#         cur = self.con.cursor()
#         cur.execute("UPDATE employee set city = %s, age = %s WHERE EmpId = %s",(self.city,self.age,self.empid))
#         self.con.commit()
#         print("updated.........")
#         cur.close()
#         self.con.close()


#      def displayAll(self):
#         cur = self.con.cursor()
#         cur.execute("select * from employee")
#         print("Display All.........")
#         record = cur.fetchall()

#         for r in record:
#            print(r)
        
                
        
# emp = EmployeeInfo()
# # emp.insert(105,'Virat','Delhi',35)
# # emp.delete(105)
# # emp.update('Pune',28,104)
# emp.displayAll()

          
          
          
          
         

          



        


