import tkinter as tk 
from tkinter import messagebox
from tkinter.filedialog import * 

def add_new_item():
    item = new_item.get()
    if item:
        listbox.insert(tk.END,item)
        new_item.delete(0,tk.END)
    else:
        messagebox.showerror("Error","Please Enter An Item")

def delete_item():
    indecies = listbox.curselection()
    for index in indecies[::-1]:
        listbox.delete(index)
    print("item deleed succecfully")

def save():
    #getting the save dialoge box with default file extension as txt
    file_to_save = asksaveasfile(defaultextension = ".txt")
    if file_to_save:
        for item in listbox.get(0,tk.END):
            print(item,file = file_to_save)
        listbox.delete(0,tk.END)

def open_file():
    #getting open dialoge box
    file_to_open = askopenfile(title = "Open File")
    if file_to_open:
        #cleaning the listbox
        listbox.delete(0,tk.END)
        #getting the content from the file
        file_data = file_to_open.readlines()
        for line_data in file_data:
            listbox.insert(tk.END,line_data)

window = tk.Tk()
window.geometry("220x220")
window.title("Memorizer")

open_button = tk.Button(window,text = "open",command = open_file)
open_button.grid(row = 0,column = 0)

delete_button = tk.Button(window,text = "delete",command = delete_item)
delete_button.grid(row = 0,column = 2)

save_button = tk.Button(window,text = "save",command = save)
save_button.grid(row = 0,column = 1)

add_button = tk.Button(window,text = "add",command = add_new_item)
add_button.grid(row = 1,column = 2)

new_item = tk.Entry(window,width = 13)
new_item.place(x = 5,y = 30)

listbox = tk.Listbox(window,width = 21,height = 8,selectmode="multiple")
listbox.place(x = 7,y = 60)

window.mainloop()