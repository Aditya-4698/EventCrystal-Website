#!C:\Users\adity\AppData\Local\Programs\Python\Python39\python.exe
import mysql.connector
import json

print("Content-Type: application/json\r\n\r\n")

con = mysql.connector.connect(
    user="Aditya",
    password="Aditya@123",
    host="localhost",
    database="venue"
)
cur = con.cursor(dictionary=True)

cur.execute("SELECT * FROM venueadd")
data = cur.fetchall()

print(json.dumps({"status": 1, "venue": data}))
