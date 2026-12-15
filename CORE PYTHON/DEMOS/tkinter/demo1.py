import tkinter as t
root = t.Tk()
root.title("My first window of GUI")   #used to give the title to web page
root.geometry("500x250") 
#lb1 = t.Label(root,text="First app",bg="blue" ,fg ="white",font=("Times New Roman",18))
#lb1.pack()
#t.Label(root,text="Top",bg="blue" ,fg ="white",font=("Times New Roman",18)).pack(side='top')
#t.Label(root,text="Bottom",bg="blue" ,fg ="white",font=("Times New Roman",18)).pack(side='bottom')
#t.Label(root,text="left",bg="blue" ,fg ="white",font=("Times New Roman",18)).pack(side='left')
#t.Label(root,text="Rigth",bg="blue" ,fg ="white",font=("Times New Roman",18)).pack(side='right')

#e=t.Entry(root,bg="yellow")
#e.pack()
#def show():
#    data = e.get()
#    print(data)
#b = t.Button(root,text="Submit",command=show)    # command is used for which action will perform after click the button
#b.pack()


#pack code
#e=t.Entry(root,bg="yellow")
#l=t.Label(root,text="Enter the Name")
#l.pack()
#e.pack()
#def show():
#    data = e.get()
#    l.config(text="Your Name is "+data)
#    print(data)
#b = t.Button(root,text="Submit",command=show)    
#b.pack()
#root.mainloop()

#grid code
#e=t.Entry(root,bg="yellow")
#l=t.Label(root,text="Enter the Name")
#l.grid(row= 2 ,column=2)
#e.grid(row=2,column=1)
#def show():
#    data = e.get()
#    l.config(text="Your Name is "+data)
#    print(data)
#b = t.Button(root,text="Submit",command=show)    
#b.grid(row = 3, column=1)
#root.mainloop()

#place code
e=t.Entry(root,bg="yellow")
l=t.Label(root,text="Enter the Name")
l.place(x=20,y=30)
e.place(x=100,y=40)
def show():
    data = e.get()
    l.config(text="Your Name is "+data)
    print(data)
b = t.Button(root,text="Submit",command=show)    
b.place(x = 3, y =1)
root.mainloop()