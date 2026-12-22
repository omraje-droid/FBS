import mysql.connector as c

con = c.connect(
    host ="localhost",
    user ="root",
    password ="Omraje@643",
    database ="aug_sep"
)

cur =con.cursor()

q = "delete from emp where eid=%s"
cur.execute(q,(1,))
print(cur.rowcount,"row is aaffected")
con.commit()