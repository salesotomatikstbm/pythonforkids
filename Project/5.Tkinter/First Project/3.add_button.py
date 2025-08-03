from tkinter import *

window = Tk()

def say_hello():
    print("Hello Kids!")

button = Button(window, text="Click Me!", command=say_hello)
button.pack()

window.mainloop()
