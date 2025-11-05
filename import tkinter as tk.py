import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# ------------------- DATABASE CONNECTION -------------------
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Naresh@9917",
    database="project"
)
cursor = con.cursor()

# ------------------- FUNCTIONS -------------------
def add_medicine():
    name = name_entry.get()
    mtype = type_entry.get()
    qty = qty_entry.get()
    price = price_entry.get()
    if name and mtype and qty and price:
        cursor.execute("INSERT INTO medicine (med_name, med_type, quantity, price) VALUES (%s,%s,%s,%s)",
                       (name, mtype, qty, price))
        con.commit()
        messagebox.showinfo("Success", "Medicine Added Successfully!")
        clear_entries()
        view_medicines()
    else:
        messagebox.showwarning("Input Error", "All fields are required!")

def view_medicines():
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute("SELECT * FROM medicine")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

def delete_medicine():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("Selection Error", "Please select a medicine to delete!")
        return
    item = tree.item(selected_item)
    med_id = item['values'][0]
    cursor.execute("DELETE FROM medicine WHERE med_id=%s", (med_id,))
    con.commit()
    messagebox.showinfo("Deleted", "Medicine deleted successfully!")
    view_medicines()

def update_medicine():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("Selection Error", "Select a medicine to update!")
        return
    item = tree.item(selected_item)
    med_id = item['values'][0]
    name = name_entry.get()
    mtype = type_entry.get()
    qty = qty_entry.get()
    price = price_entry.get()
    if name and mtype and qty and price:
        cursor.execute("UPDATE medicine SET med_name=%s, med_type=%s, quantity=%s, price=%s WHERE med_id=%s",
                       (name, mtype, qty, price, med_id))
        con.commit()
        messagebox.showinfo("Updated", "Medicine details updated successfully!")
        clear_entries()
        view_medicines()
    else:
        messagebox.showwarning("Input Error", "All fields are required!")

def clear_entries():
    name_entry.delete(0, tk.END)
    type_entry.delete(0, tk.END)
    qty_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)

def select_row(event):
    selected_item = tree.selection()
    if not selected_item:
        return
    item = tree.item(selected_item)
    data = item['values']
    clear_entries()
    name_entry.insert(0, data[1])
    type_entry.insert(0, data[2])
    qty_entry.insert(0, data[3])
    price_entry.insert(0, data[4])

# ------------------- GUI -------------------
root = tk.Tk()
root.title("💊 Pharmacy Management System")
root.geometry("750x500")
root.configure(bg="#f0f4f7")

title = tk.Label(root, text="Pharmacy Management System", font=("Arial", 20, "bold"), bg="#007acc", fg="white")
title.pack(fill="x")

frame = tk.Frame(root, bg="#f0f4f7")
frame.pack(pady=10)

tk.Label(frame, text="Medicine Name:", bg="#f0f4f7").grid(row=0, column=0, padx=10, pady=5)
name_entry = tk.Entry(frame)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="Type:", bg="#f0f4f7").grid(row=1, column=0, padx=10, pady=5)
type_entry = tk.Entry(frame)
type_entry.grid(row=1, column=1)

tk.Label(frame, text="Quantity:", bg="#f0f4f7").grid(row=2, column=0, padx=10, pady=5)
qty_entry = tk.Entry(frame)
qty_entry.grid(row=2, column=1)

tk.Label(frame, text="Price:", bg="#f0f4f7").grid(row=3, column=0, padx=10, pady=5)
price_entry = tk.Entry(frame)
price_entry.grid(row=3, column=1)

# Buttons
btn_frame = tk.Frame(root, bg="#f0f4f7")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add", command=add_medicine, width=12, bg="#4caf50", fg="white").grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Update", command=update_medicine, width=12, bg="#2196f3", fg="white").grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Delete", command=delete_medicine, width=12, bg="#f44336", fg="white").grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Clear", command=clear_entries, width=12, bg="#9e9e9e", fg="white").grid(row=0, column=3, padx=5)

# Table
columns = ("ID", "Name", "Type", "Quantity", "Price")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=120)
tree.pack(pady=10, fill="both", expand=True)
tree.bind("<ButtonRelease-1>", select_row)

view_medicines()
root.mainloop()
