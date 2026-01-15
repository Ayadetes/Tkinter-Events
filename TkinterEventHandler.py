from tkinter import *

window = Tk()
window.title("Event Handler Example")
window.geometry("300x200")

def ClickEvent(event):
    print(f"Clicked at coordinates: ({event.x}, {event.y})")

button = Button(window, text="Click Me")
button.pack()
button.bind("<Button-1>", ClickEvent)

window.mainloop()