import mysql.connector as c

con = c.connect(
    host = " localhost",
    user ="root",
    password ="Omraje@643"
)
cur = con.cursor()
cur.execute("CREATE DATABASE IF NOT EXISTS Aug_Sep")