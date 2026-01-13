from tkinter import *


window = Tk()
window.title("My Tkinter App")
window.geometry("400x300")
# label = Label(window, text="Hello, Tkinter!",font=("Arial", 24,"bold"))

my_label = Label(text="This is a new label ", font=("Arial", 24,"bold"))
# label.pack()

my_label.pack(side="top")
my_label["text"] = "That old text was replaces, I am new now. "
# my_label.config(text = "Fucking new text")

def i_got_clicked():
    print("yeah, he just clicked")

button = Button(text = "Clickeme", command=i_got_clicked)


button.pack(side="bottom")
window.mainloop()


input = Entry()
input.pack(width= 10)
print(input.get())