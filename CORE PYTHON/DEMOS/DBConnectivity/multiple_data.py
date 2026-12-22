import mysql.connector as c

con = c.connect(
    host =" localhost",
    user ="root",
    password="Omraje@643",
    database ="aug_sep"
)

cur =con.cursor()
qur = "INSERT INTO EMP VALUES (%s,%s)"
value= [(1,"Virat"),(2,"Rohit"),(3,"Om"),(4,"Rutu")]
cur.executemany(qur,value)

con.commit()
cur.execute("SELECT * FROM EMP")

data = cur.fetchall()

for i in data:
    print(i)