import sqlite3
bd = sqlite3.connect('test.db')
cur = bd.cursor()
with open('SQL.txt', 'r', encoding='utf-8') as f:
    a = f.read()
    ##cur.executescript(a)
bd.commit()
cur.execute("select sqlite_version()")
print(cur.fetchone()[0])
cur.execute("update Teacher set Experience = CAST((julianday('now') - julianday(Joining_Date)) / 365.25 AS INTEGER)")
bd.commit()

cur.execute("select * from School")
db1 = cur.fetchall()
for i in db1:
    print(i)

cur.execute("select * from Teacher")
db2 = cur.fetchall()
for i in db2:
    print(i)

cur.execute("select a.Teacher_Id, a.Teacher_Name, a.School_Id, b.School_Name, a.Joining_Date, a.Speciality, a.Salary, a.Experience from Teacher as a join School as b on a.School_Id = b.School_Id")
db3 = cur.fetchall()
for i in db3:
    print(i)
bd.close()