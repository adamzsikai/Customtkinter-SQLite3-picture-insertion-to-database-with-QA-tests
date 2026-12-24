import sqlite3
import customtkinter as ctk
from tkinter import filedialog
import time

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")



conn = sqlite3.connect("refi.db")
cursor = conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS mreferences (id INTEGER PRIMARY KEY AUTOINCREMENT, material TEXT, tulajd TEXT, photo BLOB)""")
conn.commit()

def insertdata():
    with sqlite3.connect("refi.db") as conn:
        curs = conn.cursor()
        curs.execute("INSERT INTO mreferences (material,tulajd) VALUES(?,?)",(mat.get(),szov.get()))
        conn.commit()

    dialog.set(f"DATAS UPLOADED SUCCESSFULLY TO {mat.get()}")
    win.after(3000,lambda:dialog.set(""))



def insertphoto():
    filename = filedialog.askopenfilename(title="Select picture to upload",filetypes=[("JPEG képek","*.jpg *.jpeg")])

    if filename:
        if filename.lower().endswith(('.jpg','.jpeg')):
            with open(filename,"rb") as file:
                blob_data = file.read()
            with sqlite3.connect("refi.db") as conn:
                curs = conn.cursor()
                curs.execute("UPDATE mreferences SET photo = ? WHERE material=?", (blob_data,mat.get()))
                conn.commit()
    dialog.set(f"PHOTO UPLOADED SUCCESSFULLY TO {mat.get()}")
    win.after(4000,lambda:dialog.set(""))


    mat.delete(0, 'end')
    szov.delete(0, 'end')
    dialog.set("")

def delete():
    with sqlite3.connect("refi.db")as conn:
        curs = conn.cursor()
        curs.execute ("DELETE FROM mreferences WHERE material = ?",(mat.get(),))
        conn.commit()

    mat.delete(0,'end')
    szov.delete(0,'end')
    dialog.set("MATERIAL DELETED SUCCESSFULLY")
    win.after(3000,lambda:dialog.set(""))

win = ctk.CTk()
win.geometry("670x400")
win.title("refi_project")
win.resizable(False,False)



mat=ctk.CTkEntry(master=win,text_color="#F7E704",width=250,font=("Helvetica",14),placeholder_text="MATERIAL NUMBER",corner_radius=10)
mat.grid(row=2,column=2,pady=10,padx=10)

szov=ctk.CTkEntry(master=win,text_color="#F7E704",height=61,width=650,font=("Helvetica",14),placeholder_text="CHARACTERISTICS",corner_radius=10)
szov.grid(row=3,column=2,pady=10,padx=10)

button1 = ctk.CTkButton(win,text="DATA INSERT",height=33,width=180,command=insertdata,text_color="black",fg_color="#B3FF00",corner_radius=10)
button1.grid(row=4,column=2,padx=10,pady=10)

button2 = ctk.CTkButton(win,text="PHOTO INSERT",height=33,width=180,command=insertphoto,text_color="black",fg_color="#B3FF00",corner_radius=10)
button2.grid(row=5,column=2,padx=10,pady=10)

button3 = ctk.CTkButton(win,text="DELETE DATA",height=33,width=180,command=delete,text_color="black",fg_color="#FF5E00",corner_radius=10)
button3.grid(row=6,column=2,padx=10,pady=10)

dialog=ctk.StringVar()

dialoglabel= ctk.CTkLabel(win,textvariable=dialog,text_color="#F7E704",font=("Helvetica",14),width=400)
dialoglabel.grid(row=7,column=2,padx=10,pady=60)





win.mainloop()
