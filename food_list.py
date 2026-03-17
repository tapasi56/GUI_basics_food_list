from tkinter import *

base = Tk()

base.geometry("300x300")

base.title("Food list")

box = Listbox(base, height= 200, width= 200, bg= "light blue", font= "arial", fg= "blue" )

list_label= Label(base, text= "Food list: ")
list_label.pack()

box.insert(1, "Burrito")
box.insert(2, "Smoothie bowl")
box.insert(3, "Burger")
box.insert(4, "Ice cream")
box.pack()

base.mainloop()