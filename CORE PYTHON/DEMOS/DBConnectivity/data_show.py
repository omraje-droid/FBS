import mysql.connector as c

con = c.connect(
    host =" localhost",
    user ="root",
    password="Omraje@643",
    database ="aug_sep"
)

cur =con.cursor()

# Display all employee records
cur.execute("SELECT * FROM EMP")

data = cur.fetchall()

for i in data:
    print(i)

con.close()