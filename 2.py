import sqlite3
import pandas as pd

bd = sqlite3.connect('Students.db')
cur = bd.cursor()
students = pd.read_sql("select * from Students", bd)
print(students)
'''
a = pd.DataFrame({
    students.columns[0]: [205,206,207],
    students.columns[1]: ['Иван1','Иван2','Иван3'],
    students.columns[2]: [1,1,1]
})
a.to_sql('Students', con=bd, if_exists='append', index=False)'''
##cur.execute("create table Cars (Car text not null,Student_Id INTEGER, foreign key (Student_Id) references Students('Student_Id'))")
##cur.execute("insert into Cars (Car, Student_Id) values ('Машина1', 205), ('Машина2', 206), ('Машина3', 207)")
bd.commit()
b = pd.read_sql("select a.Student_name, b.Car from Students as a join Cars as b on a.Student_Id = b.Student_Id", bd)
print(b)
b.to_excel('task2.xlsx')
bd.close()

