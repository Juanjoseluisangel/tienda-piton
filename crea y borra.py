from customtkinter import *
import customtkinter
from sqlite3 import *
from tkinter import ttk


basedd= connect("Tienda.db")
cr = basedd.cursor()

cr.execute('''
    CREATE TABLE IF NOT EXISTS productos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    precio INTEGER NOT NULL,
    stock INTEGER NOT NULL)
    ''')


def rell_tab(tabla):
    cr.execute('''
    SELECT * FROM productos''')
    datos = cr.fetchall()
    for dato in datos:
        tabla.insert("","end",values=dato)

def lim_tab(tabla):
    for item in tabla.get_children():
        tabla.delete(item)

app=CTk()
app.title("Tienda piton")

tabla=ttk.Treeview(app,columns=("ID","Nombre", "Precio","Stock"), show="headings")

tabla.heading("ID", text="ID")
tabla.heading("Nombre", text="Nombre")
tabla.heading("Precio", text="Edad")
tabla.heading("Stock", text="Stock")

for col in tabla["columns"]:
    tabla.column(col, anchor="center", width=100)

tabla.pack()

rell_tab(tabla)
tabla.after(2000, lambda: lim_tab(tabla))

app.mainloop()