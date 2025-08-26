from tkinter import *
 
from tkinter import messagebox
 
pencere = Tk()
 
from tkinter import *
 
from tkinter import messagebox
 
pencere = Tk()
 
pencere.title("www.bilisimhocamyusufbalyemez.com")
pencere.geometry("400x300")
 
uygulama = Frame(pencere)
uygulama.grid()
 
Lb1 = Listbox(uygulama)
Lb1.insert(1, " Fenerbahçe")
Lb1.insert(2, "Ajax")
Lb1.insert(3, "Barcelona")
Lb1.insert(4, "Liverpool")
Lb1.insert(5, "PSG")
Lb1.grid(padx=110, pady=10)
 
pencere.mainloop()