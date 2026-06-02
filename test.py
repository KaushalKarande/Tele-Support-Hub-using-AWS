import mysql.connector

conn = mysql.connector.connect(
    host="telesupporthub.cqt0wgy40hae.us-east-1.rds.amazonaws.com",
    user="admin",
    password="Kaushal6282",
    database="telesupporthub"
)

print("Database Connected Successfully!")
conn.close()