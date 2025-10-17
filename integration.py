import tkinter as tk
import sqlite3

root = tk.Tk()
root.title("THREE Layer Architecture")
root.geometry("300x350")

labek_id=tk.Label(root, text="Student ID:")
labek_id.pack(pady=(15,5))
entry_id=tk.Entry(root, width=25)
entry_id.pack()

labek_name=tk.Label(root, text="Student Name:")
labek_name.pack(pady=(15,5))
entry_name=tk.Entry(root, width=25)
entry_name.pack()

def print_student():
    student_id = entry_id.get()
    student_name = entry_name.get()
    print("Student ID:{}".format(student_id))
    print("Student Name:{}". format(student_name))
    print("-"*30)

button_print=tk.Button(root, text="Print", command=print_student)
button_print.pack(pady=15)


conn=sqlite3.connect('student.db')# connect to db
cursor =conn.cursor() # cursor to execute sql code
def create_student():
    student_id = entry_id.get()
    student_name = entry_name.get()

    cursor.execute("insert into db_student(id_student_id, id_student_name) values(?,?)", (student_id, student_name))

    conn.commit() 
    print("Student ID:{}".format(student_id))
    print("Student Name:{}". format(student_name))
    print("-"*30)
button_create=tk.Button(root, text="Create ", command=create_student)
button_create.pack(pady=20)
def overview_student():
    cursor.execute("select * from db_student")
    record=cursor.fetchall()
    print(record)
button_overview=tk.Button(root, text="Overview ", command=overview_student)
button_overview.pack(pady=25)

root.mainloop()