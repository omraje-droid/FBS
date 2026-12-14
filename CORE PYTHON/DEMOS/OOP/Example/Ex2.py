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

e1=Student("om",24)
e1.display()