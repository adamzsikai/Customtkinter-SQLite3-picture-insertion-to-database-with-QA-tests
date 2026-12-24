import sqlite3
import customtkinter as ctk
from PIL import Image
import io
from customtkinter import CTkImage

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

def query():
    with sqlite3.connect("refi.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM mreferences WHERE material = ?", (mat.get(),))
        result = cursor.fetchone()

    if result and result[0]:
        tulajd=result[2]
        kep_blob = result[3]
        image = Image.open(io.BytesIO(kep_blob))

        image.thumbnail((win.winfo_width() - 100, win.winfo_height() - 200), Image.LANCZOS)
        ctk_image = CTkImage(light_image=image, dark_image=image, size=image.size)

        kep_label.configure(image=ctk_image, text="")
        kep_label.image = ctk_image
        dialog.set("")
        tul.set(tulajd)
    else:
        dialog.set(f"{mat.get()} NOT FOUND!")

# Ablak
win = ctk.CTk()
win.geometry("1200x800")
win.title("refi_project")

# Fő layout: 2 sor, felső vezérlők, alsó kép
win.grid_rowconfigure(0, weight=0)  # felső vezérlők
win.grid_rowconfigure(1, weight=1)  # képframe
win.grid_columnconfigure(0, weight=1)

#FUNCTIONS:
top_frame = ctk.CTkFrame(win)
top_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=10)
top_frame.grid_columnconfigure((0, 1, 2), weight=1)

mat = ctk.CTkEntry(top_frame, text_color="#F7E704", height=33, font=("Helvetica",14), placeholder_text="MATERIAL NUMBER", corner_radius=10)
mat.grid(row=0, column=0, padx=10, pady=10, sticky="ew")

button1 = ctk.CTkButton(top_frame, text="SEARCH", height=33, command=query, text_color="black", fg_color="#B3FF00", corner_radius=10)
button1.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

dialog = ctk.StringVar()
dialoglabel = ctk.CTkLabel(top_frame, textvariable=dialog, text_color="#F7E704", font=("Helvetica",14))
dialoglabel.grid(row=0, column=2, padx=10, pady=10, sticky="w")

#PHOTO AND CHARACTERISTICS:
image_frame = ctk.CTkFrame(win)
image_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
image_frame.grid_rowconfigure(0, weight=1)
image_frame.grid_columnconfigure(0, weight=1)

tul=ctk.StringVar()
tulajdons= ctk.CTkLabel(image_frame,textvariable=tul,text_color="#F7E704",font=("Helvetica",14))
tulajdons.grid(row=1,column=0,padx=10,pady=10,sticky="nsew")

kep_label = ctk.CTkLabel(image_frame,text="")
kep_label.grid(row=0, column=0, sticky="nsew")

win.mainloop()
