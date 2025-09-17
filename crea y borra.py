import attr.validators
from customtkinter import *
import customtkinter
from sqlite3 import *
from tkinter import ttk
from tkinter import messagebox


basedd= connect("Tienda.db")
cr = basedd.cursor()

cr.execute('''
    CREATE TABLE IF NOT EXISTS productos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    precio INTEGER NOT NULL,
    stock INTEGER NOT NULL)
    ''')
basedd.commit()


def rell_tab(tabla):
    cr.execute('''
    SELECT * FROM productos''')
    datos = cr.fetchall()
    for dato in datos:
        tabla.insert("","end",values=dato)

def lim_tab(tabla):
    for item in tabla.get_children():
        tabla.delete(item)

def ag():
    def agre():
        a1=caj1.get()
        a2=caj2.get()
        a3=caj3.get()
        if a1 and a2 and a3:
            cr.execute('''
                INSERT INTO productos (nombre, precio, stock)
                VALUES (?,?,?)
                ''',(a1, a2, a3))
            basedd.commit()
            messagebox.showinfo("Aviso","Guardado")
            tabla.after(0000, lambda: lim_tab(tabla))
            tabla.after(0000, lambda: rell_tab(tabla))

    a=CTkToplevel(app)
    a.geometry("270x360")
    a.title("Agregar palabra")
    a.attributes("-topmost",True)
    tx1=CTkLabel(a,text="Ingresa el nuevo producto")
    tx2 = CTkLabel(a,text="Ingresa el precio")
    tx3 = CTkLabel(a,text="Ingresa la cantidad disponible")
    caj1=CTkEntry(a,width=250, height=30)
    caj2 = CTkEntry(a, width=250, height=30)
    caj3 = CTkEntry(a, width=250, height=30)
    bttaa=CTkButton(a,text="Agregar", command=agre)

    tx1.grid(row=0, column=0, padx=10, pady=5)
    tx2.grid(row=2, column=0, padx=10, pady=5)
    tx3.grid(row=4, column=0, padx=10, pady=5)
    caj1.grid(row=1, column=0, padx=10, pady=5)
    caj2.grid(row=3, column=0, padx=10, pady=5)
    caj3.grid(row=5, column=0, padx=10, pady=5)
    bttaa.grid(row=6, column=0, padx=10, pady=5)

def el():
    def elim():
        e1=caj1.get()
        if e1:
            cr.execute('''
            DELETE FROM productos 
            WHERE id = ?''',(e1,))
            basedd.commit()
            messagebox.showinfo("Aviso", "Eliminado")
            tabla.after(0000, lambda: lim_tab(tabla))
            tabla.after(0000, lambda: rell_tab(tabla))

    e=CTkToplevel(app)
    e.geometry("270x360")
    e.title("Eliminar palabra")
    e.attributes("-topmost",True)
    tx1 = CTkLabel(e, text="Ingresa el ID que deseas eliminar")
    caj1 = CTkEntry(e, width=250, height=30)
    bttee=CTkButton(e,text="ELIMINAR",command=elim)

    tx1.grid(row=0, column=0, padx=10, pady=5)
    caj1.grid(row=1, column=0, padx=10, pady=5)
    bttee.grid(row=2, column=0, padx=10, pady=5)


app=CTk()
app.title("Tienda piton")

tabla=ttk.Treeview(app,columns=("ID","Nombre", "Precio","Stock"), show="headings")

tabla.heading("ID", text="ID")
tabla.heading("Nombre", text="Nombre")
tabla.heading("Precio", text="Edad")
tabla.heading("Stock", text="Stock")

for col in tabla["columns"]:
    tabla.column(col, anchor="center", width=100)



btta = CTkButton(app,text="Agregar", command=ag)
btte = CTkButton(app,text="Eliminar", command=el)
bttm = CTkButton(app,text="Modificar")

rell_tab(tabla)



tabla.grid(row=0,column=0,columnspan=3)
btta.grid(row=1,column=0)
btte.grid(row=1,column=2)


app.mainloop()