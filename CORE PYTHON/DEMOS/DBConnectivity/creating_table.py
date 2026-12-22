import mysql.connector as c

con = c.connect(
    host ="localhost",
    user ="root",
    password ="Omraje@643",
    database = "aug_sep"
)

cur= con.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS EMP(eid int,name varchar(20))")
cur.execute("SHOW TABLES")

for i in cur:
    print(i)