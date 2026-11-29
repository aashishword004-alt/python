import mysql.connector

db = mysql.connector.connect(
    user="root",
    port=3308,
    password="",
    database="python"
)
cur = db.cursor()
q="INSERT INTO student(name,city) VALUES ('Rohan','Ahmedabad')"
cur.execute(q)
db.commit()
print("Data insert Successfully")
db.close()
cur.close()
