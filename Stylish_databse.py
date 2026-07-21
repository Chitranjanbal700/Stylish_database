import tkinter as tk
from tkinter import ttk
import sqlite3 as sq


# Window

root = tk.Tk()
root.geometry("600x600")
root.title("Student Database")
root.configure(bg="lightblue")


# Database

db = sq.connect("Students.db")
cursor = db.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS STUDENTS(
    id INTEGER PRIMARY KEY,
    name TEXT,
    branch TEXT
)
""")

db.commit()


# Insert Data

def insert_data(id, name, branch):

    cursor.execute(
        "INSERT INTO STUDENTS(id,name,branch) VALUES(?,?,?)",
        (id, name, branch)
    )

    db.commit()



# Show Data

def view_table():

    # old data remove
    for row in table.get_children():
        table.delete(row)


    cursor.execute("SELECT * FROM STUDENTS")

    data = cursor.fetchall()


    for row in data:
        table.insert("", tk.END, values=row)



# Submit

def ans():

    id = entry.get()
    name = entry2.get()
    branch = entry3.get()


    if not id.isdigit():
        result.config(text="ID only numbers allowed")
        return


    if not name.isalpha():
        result.config(text="Name only alphabets allowed")
        return


    if not branch.isalpha():
        result.config(text="Branch only alphabets allowed")
        return


    try:

        insert_data(int(id), name, branch)

        result.config(text="Data Inserted Successfully")

        view_table()

        refresh()


    except sq.IntegrityError:

        result.config(text="ID already exists")



#Refresh

def refresh():

    entry.delete(0, tk.END)
    entry2.delete(0, tk.END)
    entry3.delete(0, tk.END)



#Exit

def exist():

    db.close()
    root.destroy()



#GUI 

tk.Label(
    root,
    text="Enter ID"
).pack()

entry = tk.Entry(root)
entry.pack()



tk.Label(
    root,
    text="Enter Name"
).pack()

entry2 = tk.Entry(root)
entry2.pack()



tk.Label(
    root,
    text="Enter Branch"
).pack()

entry3 = tk.Entry(root)
entry3.pack()



# Buttons

tk.Button(
    root,
    text="Submit",
    command=ans
).pack(pady=5)



tk.Button(
    root,
    text="Show Database",
    command=view_table
).pack(pady=5)



tk.Button(
    root,
    text="Refresh",
    command=refresh
).pack(pady=5)



tk.Button(
    root,
    text="Exit",
    command=exist
).pack(pady=5)



# Result label

result = tk.Label(
    root,
    text="",
    bg="lightblue"
)

result.pack()



# Table View

table = ttk.Treeview(
    root,
    columns=("ID","Name","Branch"),
    show="headings"
)


table.heading("ID", text="ID")
table.heading("Name", text="Name")
table.heading("Branch", text="Branch")


table.column("ID", width=50)
table.column("Name", width=150)
table.column("Branch", width=150)


table.pack(pady=20)



# Run app

root.mainloop()