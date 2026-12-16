
import pickle
class Student:
    def __init__(self,name,rollno):
        self.name=name
        self.rollno = rollno

    def getName(self):
        return self.name
    def setName(self,newName):
        self.name = newName

    def getrollno(self):
        return self.rollno
    def setrollno(self,newRollno):
        self.rollno = newRollno

    def display(self):
        print(f"Student Name ={self.name} Rollno ={self.rollno}")

    def __str__(self):       #convert the data in string format
        return f"{self.name}\t{self.rollno}"
    
e1=Student("om",24)
e2=Student("shiv",20)
e3=Student("rutuja",28)

#e1.display()
#e2.display()
#e3.display()    

# we want to get all data in string format for laod in text file.
#so we use the _str_ method in class .


with open ("abcd.txt","w") as f:
    f.write(str(e1))
    f.write(str(e2))
    f.write(str(e3))     

with open ("abcd.txt","r") as f: # for getting the data in text file use file.txt
    d=f.read()
    #print(d)

f= open("demo.dat","ab")   # for getting the data in binary file use file.dat
pickle.dump(e3,f)
pickle.dump(e2,f)

#f = open("demo.dat","rb+")
#d=pickle.load(f)
#d.display()
#d1=pickle.load(f)
#d1.display()
#d2=pickle.load(f)
#d2.display()

#for multiple object by using list data converted into string

f=open("demo.dat","wb+")
li=[str(e1),str(e2),str(e3)]
pickle.dump(li,f)
f.seek(0)  # cursur will goes to last so we use this.
d=pickle.load(f)


f=open("demo2.dat","wb+")
li=[e1,e2,e3]
pickle.dump(li,f)
f.seek(0)
d=pickle.load(f)
for i in d:
    i.display()
