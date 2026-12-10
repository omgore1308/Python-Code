
import mysql.connector

con = mysql.connector.connect(
    host = "localhost",
    username = "root",
    password = "root",
    database = "python"
)

cur = con.cursor()
query = "insert into Employee(EmpId,Name,city,age)values(%s,%s,%s,%s)"
data = (104,'john','Goo',26)
cur.execute(query,data)
con.commit()
print("Inserted....!")
cur.close()
con.close()


