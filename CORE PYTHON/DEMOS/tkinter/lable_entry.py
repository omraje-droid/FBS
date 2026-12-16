import tkinter as t
root = t.Tk()
root.title("My first window of GUI")   #used to give the title to web page
root.geometry("500x250") 
lb1 = t.Label(root,text="First app",bg="blue" ,fg ="white",font=("Times New Roman",18))
lb1.pack()
t.Label(root,text="Top",bg="blue" ,fg ="white",font=("Times New Roman",18)).pack(side='top')
t.Label(root,text="Bottom",bg="blue" ,fg ="white",font=("Times New Roman",18)).pack(side='bottom')
t.Label(root,text="left",bg="blue" ,fg ="white",font=("Times New Roman",18)).pack(side='left')
t.Label(root,text="Rigth",bg="blue" ,fg ="white",font=("Times New Roman",18)).pack(side='right')

e=t.Entry(root,bg="yellow")
e.pack()
def show():
   data = e.get()
   print(data)
b = t.Button(root,text="Submit",command=show)    # command is used for which action will perform after click the button
b.pack()

root.mainloop()