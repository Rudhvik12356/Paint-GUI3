import tkinter as tk
from tkinter import messagebox

def show_details():
    details = (
        f"NAME     : {contact['name']}\n"
        f"ADDRESS  : {contact['address']}\n"
        f"MOBILE   : {contact['mobile']}\n"
        f"E-MAIL   : {contact['email']}\n"
        f"BIRTHDAY : {contact['birthday']}"
    )
    messagebox.showinfo("Address Book", details)

screen = tk.Tk()
screen.title("Address Book")
screen.geometry("500x350")

contact = {
    "name": "Surabhi",
    "address": "Bangalore",
    "mobile": "8979797979",
    "email": "surabhi12@jetlearn.com",
    "birthday": "2 Oct"
}

listbox = tk.Listbox(screen, width=25, height=15)
listbox.place(x=20, y=50)
listbox.insert(tk.END, contact["name"])

editButton = tk.Button(screen, text="Edit", width=10)
editButton.place(x=20, y=280)

deleteButton = tk.Button(screen, text="Delete", width=10)
deleteButton.place(x=110, y=280)

button_open = tk.Button(screen, text="Open", width=10, command=show_details)
button_open.place(x=350, y=10)

tk.Label(screen, text="Email:").place(x=250, y=80)
tk.Entry(screen, width=25).place(x=300, y=80)

tk.Label(screen, text="Birthday:").place(x=250, y=110)
tk.Entry(screen, width=25).place(x=300, y=110)

updateButton = tk.Button(screen, text="Update/Add", width=12)
updateButton.place(x=350, y=150)

saveButton = tk.Button(screen, text="Save", width=30)
saveButton.place(x=250, y=280)

screen.mainloop()
