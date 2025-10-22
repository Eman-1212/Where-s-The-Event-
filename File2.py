# Import necessary libraries
from tkinter import *
from tkinter import messagebox

# Setup Tkinter Window
root = Tk()
root.geometry("200x400")

# Function for Displaying Warning Message
# This will be called once the button is clicked
# messagebox.showwarning("Window Name", "Text to be displayed")
def msg():
    messagebox.showwarning("Alert", "Stop! Virus Found.")

# Adding Button Widget to Window
button = Button(root, text="Scan for Virus", command=msg)
button.place(x=40, y=60)

def info():
    messagebox.showwarning("Information", "No info found!!.")

# show info
button = Button(root, text="Show Info ", command=info)
button.place(x=40, y=90)

def warning():
    messagebox.showwarning("!!WARNING!!", "Please restart your browser!.")

# show warning
button = Button(root, text="Show Warning ", command=warning)
button.place(x=40, y=120)

def error():
    messagebox.showwarning("Error", "No info error diagnosed!!.")

# show error
button = Button(root, text="Show Error ", command=error)
button.place(x=40, y=150)

def askquestion():
    messagebox.showwarning("Question???", "Are u from laptop???.")

# ask question
button = Button(root, text="Ask Question ", command=askquestion)
button.place(x=40, y=180)

def askokcancel():
    messagebox.showwarning("Ask Ok Cancel", "OK / Cancel.")

# ask ok cancel
button = Button(root, text="Ask OK cancel ", command=askokcancel)
button.place(x=40, y=210)

def askyesno():
    messagebox.showwarning("Ask Yes No", "Yes / No.")

# show askyesno
button = Button(root, text="Ask Yes No ", command=askyesno)
button.place(x=40, y=240)

def askretrycancel():
    messagebox.showwarning("Ask Retry Cancel", "Retry / Cancel.")

# show askretry cancel
button = Button(root, text="    Ask Retry Cancel ", command=askretrycancel)
button.place(x=40, y=150)

# Entering main event loop
root.mainloop()

