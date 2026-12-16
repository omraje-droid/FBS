import tkinter as t
root = t.Tk()
root.title("My first window of GUI")   #used to give the title to web page
root.geometry("500x250") 
e=t.Entry(root,bg="yellow")
l=t.Label(root,text="Enter the Name")
l.grid(row=1 ,column=1)
e.grid(row=1,column=2)
def show():
   data = e.get()
   l.config(text="Your Name is "+data)
   print(data)
b = t.Button(root,text="Submit",command=show)    
b.grid(row=1,column=3)
root.mainloop()