from tkinter import *
from tkinter import messagebox

appointments = []

# Function to book appointment
def book_appointment():
    name = name_entry.get()
    date = date_entry.get()
    time = time_entry.get()

    if name == "" or date == "" or time == "":
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    appointment = f"Name: {name} | Date: {date} | Time: {time}"
    appointments.append(appointment)

    appointment_list.insert(END, appointment)

    name_entry.delete(0, END)
    date_entry.delete(0, END)
    time_entry.delete(0, END)

    messagebox.showinfo("Success", "Appointment Booked Successfully!")

# Function to delete appointment
def delete_appointment():
    selected = appointment_list.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select an appointment to delete")
        return

    appointment_list.delete(selected)
    appointments.pop(selected[0])

# Main Window
root = Tk()
root.title("Appointment Booking System")
root.geometry("500x500")

# Heading
title = Label(root, text="Appointment Booking System",
              font=("Arial", 16, "bold"))
title.pack(pady=10)

# Name
Label(root, text="Patient Name").pack()
name_entry = Entry(root, width=40)
name_entry.pack(pady=5)

# Date
Label(root, text="Appointment Date (DD/MM/YYYY)").pack()
date_entry = Entry(root, width=40)
date_entry.pack(pady=5)

# Time
Label(root, text="Appointment Time (HH:MM)").pack()
time_entry = Entry(root, width=40)
time_entry.pack(pady=5)

# Book Button
book_btn = Button(root,
                  text="Book Appointment",
                  command=book_appointment,
                  bg="green",
                  fg="white")
book_btn.pack(pady=10)

# Appointment List
Label(root, text="Booked Appointments").pack()

appointment_list = Listbox(root, width=70, height=10)
appointment_list.pack(pady=10)

# Delete Button
delete_btn = Button(root,
                    text="Delete Appointment",
                    command=delete_appointment,
                    bg="red",
                    fg="white")
delete_btn.pack(pady=10)

root.mainloop()