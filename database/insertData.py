from db import getconnection;

conn = getconnection()
cur = conn.cursor()

q="INSERT INTO student(name,city) VALUES ('Mayank','Ahmedabad')"
cur.execute(q)
conn.commit()
print("Data insert Successfully")
conn.close()
cur.close()
