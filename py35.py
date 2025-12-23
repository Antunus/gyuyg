# 1. Import Tkinter module
# 2. Create the GUI application main window
# 3. Add widgets

from tkinter import *

window = Tk()
window.title("tkinter sample window")
window.geometry('400x200')

# label 
greeting = Label (text="Hello, Tkinter!" , fg="Black" , bg="LightGray" )
#button
button = Button (text="Click Me", fg="Black", bg="LightBlue")
# entry
entry = Entry(fg="Black", bg="White", width=30)

greeting.pack()
button.pack()
entry.pack()

frame = Frame(master=window, relief=RAISED, borderwidth=5)
frame.pack()
label = Label (master = frame, text="This is a label inside a frame")
label.pack()

textbox = Text (fg="Black", bg="White")
textbox.pack()
window.mainloop()
