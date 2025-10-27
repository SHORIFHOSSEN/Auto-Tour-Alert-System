import sqlite3

# Establish a connection and a cursor
connection = sqlite3.connect("data.db")
cursor = connection.cursor()

#Querry all data based on a condition
cursor.execute("SELECT * FROM events WHERE date ='2088.10.15'")
rows = cursor.fetchall()
print(rows)

#Querry certain columns based on a condition
cursor.execute("SELECT band,date FROM events WHERE date ='2088.10.15'")
rows = cursor.fetchall()
print(rows)

#Inset a new rows
new_rows = [('Cats', 'Cat city', '2088.10.17'),
            ('hens', 'Hen City', '2088.10.17')]
cursor.executemany("INSERT INTO events VALUES(?,?,?)",new_rows)
connection.commit()


#Querry all data
cursor.execute("SELECT * FROM events")
rows = cursor.fetchall()
print(rows)
