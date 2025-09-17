"PROJECT DAFTAR AGENDAKU"

import tkinter as tk
from tkinter import messagebox
# Create the main window
window = tk.Tk()

# Element
window.title("DAFTAR AGENDAKU")
window.geometry("400x400")
window.configure(bg="black")
tombol = tk.Button(window, text="X", command=window.quit, bg="red", fg="white")
tombol.place(x=370, y=10)
tombol.config(width=2, height=1)
window.resizable(False, False)

# Label and Text Area
label = tk.Label(window, text="DAFTAR AGENDAKU", bg="lightblue", font=("Arial", 16))
label.pack(pady=10)
text_area = tk.Text(window, height=2, width=40
                    , font=("Arial", 16)
                    , bg="white", fg="black"
                    , borderwidth=2, relief="solid")
text_area.pack(pady=10)

# Button
def add_agenda():
    agenda = text_area.get("1.0", tk.END).strip()
    if agenda:
        with open("agenda.txt", "a") as file:
            file.write(agenda + "\n")
        text_area.delete("1.0", tk.END)
        tk.messagebox.showinfo("Info", "Agenda added successfully!")
add_button = tk.Button(window, text="Add Agenda", command=add_agenda)
add_button.pack(pady=10)

# Display existing agendas
def display_agendas():
    try:
        with open("agenda.txt", "r") as file:
            agendas = file.readlines()
        agenda_list.delete(0, tk.END)
        for agenda in agendas:
            agenda_list.insert(tk.END, agenda.strip())
    except FileNotFoundError:
        pass
agenda_list = tk.Listbox(window, width=50, height=2, bg="white", fg="black", borderwidth=2, relief="solid")
agenda_list.pack(pady=10)
display_agendas()

# Refresh button
refresh_button = tk.Button(window, text="Refresh Agendas", command=display_agendas)
refresh_button.pack(pady=5)

# Delete all agendas
def delete_agendas():
    if messagebox.askyesno("Confirm", "Are you sure you want to delete all agendas?"):
        open("agenda.txt", "w").close()
        agenda_list.delete(0, tk.END)
        tk.messagebox.showinfo("Info", "All agendas deleted!")
delete_button = tk.Button(window, text="Delete All Agendas", command=delete_agendas, bg="red", fg="white")
delete_button.pack(pady=5)

# Run the application
window.mainloop()
