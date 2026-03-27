from tkinter import *

window = Tk()

def handle_keypress(event):
    print("Key pressed:", event.char)

window.bind("<Key>", handle_keypress)

window.mainloop()
