import mysql.connector
from db import info 

try:
    conn=mysql.connector.connect(**info)
    print("Connection Successfull!")
except:
    print("Not able to connect!")
cursor=conn.cursor()

# To create database
query='create database if not exists 10000coders'
cursor.execute(query)
# Using/selecting database
cursor.execute('use 10000coders')

# Creating a table with id, name, course, 
try:
    create_table="""create table if not exists students(
    Id int auto_increment primary key, Name varchar(100),Email varchar(100),
    Course varchar(100),Joined_date date)"""
    cursor.execute(create_table)
except:
    print("something went wrong!")

# insert single row of data
# def insertSingleRow(data):
#     try:
#         insertdata="""insert into students(Name,Email,Course,Joined_date) values(%s,%s,%s,%s)"""
#         cursor.execute(insertdata,data)
#         print("data insertd")
#     except:
#         print("something went wrong!")
# insertSingleRow('suresh','suresh@gmail.com','PFS','2025-04-06')
# insertSingleRow('akhil','akhil@gmail.com','PFS','2025-04-06')
# insertSingleRow((input('enter name'),input('enter mail'),input('enter course'),input('enter joined_date')))



# insert multiple rows of data at a time
# def insertMultipleRows(data):
#     try:
#         insertquery="""insert into students(Name,Email,Course,Joined_date) values(%s,%s,%s,%s)"""
#         cursor.executemany(insertquery,data)
#     except:
#         print("something went wrong!")
# insertMultipleRows([('shanmukh','shanmukh@gmial.com','PFS','2025-06-12'),
#             ('tarun','tarun@gmail.com','PFS','2025-06-12'),
#             ('sharanya','sharanya@gmail.com','PFS','2025-06-12')])

def getRecords():
    try:
        query="select * from students"
        cursor.execute(query)
        result=cursor.fetchall()
        for row in result:
            print(row)
    except:
        print("error occured!")
getRecords()


conn.commit()
cursor.close()
conn.close()