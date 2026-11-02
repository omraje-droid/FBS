class Student:

    def __init__(self,rollno,name,mark):
        self.rollno = rollno
        self.name = name
        self.mark = mark

    def getRollno(self):
        return self.rollno
    def setRollno(self,newRollno):
        self.rollno = newRollno

    def getName(self):
        return self.name
    def setName(self,newName):
        self.name  = newName

    def getMark(self):
        return self.mark
    def setMark(self,newMark):
        self.mark = newMark

    def display(self):
        print(f"Roll no ={self.rollno} Name ={self.name} Marks ={self.mark} ")

e1 = Student(1234 , "Om" , 75.9)
e2 = Student(1233,"Rushi",55.00)

e2.display()
e1.display()
print(e2.getName())  

e2.setRollno(234) #get the new or changing  rollno from the use
e2.setName("Om")
e2.setMark(65.98)

e2.display() #This is used to print or display the def function in class student. 



