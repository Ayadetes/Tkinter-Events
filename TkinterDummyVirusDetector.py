from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Dummy Virus Detector")
window.geometry("300x200")

def DetectVirus(event=None):
    messagebox.showwarning("Alert", "Virus Detected!")


button = Button(window, text="Scan for Viruses", command=DetectVirus)
button.place(x=150, y=100)

window.mainloop()