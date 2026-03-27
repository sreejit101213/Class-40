from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Virus Detected")
root.geometry("200x200")

def scan_viruses():
    messagebox.showwarning("Alert", "Stop! Virus Found.")
    messagebox.showinfo("Info", "Please run a full system scan immediately.")
    messagebox.showerror("Error", "Virus detected on your system.")
    
    askyesno = messagebox.askyesno("Confirmation", "Do you want to quarantine the virus?")
    if askyesno:
        messagebox.showinfo("Quarantine", "The virus has been quarantined.")
    else:
        messagebox.showwarning("Warning", "The virus has not been quarantined. Please take action immediately.")

button = Button(root, text="Scan for Viruses", command=scan_viruses)
button.place(x=40, y=80)

root.mainloop()