from db import getconnection;

conn = getconnection()
cur = conn.cursor()

q= "select * from student"
cur.execute(q)
records = cur.fetchall()
for rw in records:
    print("Roll No :" ,rw[0],"Name : " , rw[1],"Ciry : " , rw[2])