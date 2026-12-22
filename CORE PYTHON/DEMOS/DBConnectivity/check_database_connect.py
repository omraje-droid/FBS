import mysql.connector as c
con=c.connect(
    host="localhost",
    user="root",
    password="Omraje@643"
)
# if con.is_connected:
#     print("Done")
# else:
#     print("Not Done")   

cur = con.cursor()

#cur.execute("create database Aug_Sep")
cur.execute("CREATE DATABASE IF NOT EXISTS Aug_Sep")
