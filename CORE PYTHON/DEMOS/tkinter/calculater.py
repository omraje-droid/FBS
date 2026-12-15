import tkinter as t    #we use tkinter because with out internet we can se the result.
## I will create basic ""GUI"" layout of calculator using Python Tkinter.
root =t.Tk()
root .title("calculator")
root . geometry("200x170")
e = t.Entry(root,bg ="skyblue",width=9)
b = t.Button(root,text="⬅️",width=5)
be = t.Button(root,text="AC",width=5)
eq = t.Button(root,text="🟰",width=5)
e.grid(row=1,column=4)
b.grid(row=1,column=1)
be.grid(row=1,column=2)
eq.grid(row=1,column=3)
def one():                      # e.insert  this is used for insert the value in ENTRY block .
    e.insert(t.END,"1")         #END WILL USE BECAUSE IF WE FIRST GIVE 1 THEN WE WANT TO GIVE 3 WE GET 3 AFTER 1 BECAUSE OF ""END""
b1 = t.Button(root,text="1",width=5,command=one)
def two():
    e.insert(t.END,"2")
b2 = t.Button(root,text="2",width=5,command=two)
def three():
    e.insert(t.END,"3")
b3 = t.Button(root,text="3",width=5,command=three)
def four():
    e.insert(t.END,"4")
b4 = t.Button(root,text="4",width=5,command=four)
def five():
    e.insert(t.END,"5")
b5 = t.Button(root,text="5",width=5,command=five)
def six():
    e.insert(t.END,"6")
b6 = t.Button(root,text="6",width=5,command=six)
def seven():
    e.insert(t.END,"7")
b7 = t.Button(root,text="7",width=5,command=seven)
def eight():
    e.insert(t.END,"8")
b8 = t.Button(root,text="8",width=5,command=eight)
def nine():
    e.insert(t.END,"9")
b9 = t.Button(root,text="9",width=5,command=nine)
def zero():
    e.insert(t.END,"0")
b0 = t.Button(root,text="0",width=5,command=zero)
def mult():
    e.insert(t.END,"✖️")
m  = t.Button(root,text="✖️",width=5,command=mult)
def add():
    e.insert(t.END,"➕")
a  = t.Button(root,text="➕",width=5,command=add)
def sub():
    e.insert(t.END,"➖")
s  = t.Button(root,text="➖",width=5,command=sub)
def div():
    e.insert(t.END,"➗")
d  = t.Button(root,text="➗",width=5,command=div)
def symbol():
    e.insert(t.END,".")
d1 = t.Button(root,text=".",width=5,command=symbol)
def percentage():
    e.insert(t.END,"%")
d2 = t.Button(root,text="%",width=5,command=percentage)
b1.grid(row=4,column=1)
b2.grid(row=4,column=2)
b3.grid(row=4,column=3)
b4.grid(row=3,column=1)
b5.grid(row=3,column=2)
b6.grid(row=3,column=3)
b7.grid(row=2,column=1)
b8.grid(row=2,column=2)
b9.grid(row=2,column=3)
b0.grid(row=5,column=2)
d1.grid(row=5,column=1)
d2.grid(row=5,column=3)
m.grid(row=2,column=4)
a.grid(row=3,column=4)
s.grid(row=4,column=4)
d.grid(row=5,column=4)
root.mainloop()
