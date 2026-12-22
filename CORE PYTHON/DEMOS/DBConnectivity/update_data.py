import mysql.connector as c

con = c.connect(
    host =" localhost",
    user ="root",
    password="Omraje@643",
    database ="aug_sep"
)

cur =con.cursor()

q = "UPDATE EMP SET NAME =%s WHERE EID =%s"
cur.execute(q,("Rahul",1))
print(cur.rowcount,"row is aafected")
con.commit()

cur.execute("SELECT * FROM EMP")

data = cur.fetchall()

for i in data:
    print(i)