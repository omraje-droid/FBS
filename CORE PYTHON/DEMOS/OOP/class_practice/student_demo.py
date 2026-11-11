class Student:
    iName = "FBS"
    sCount = 0
    def __init__(self,rollno,name,mark):
        self.rollno = rollno
        self.name = name
        self.mark = mark
        Student.sCount+=1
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
        
    @staticmethod
    def login():
        print("you are login!")

    def display(self):
        print(f"Roll no ={self.rollno} Name ={self.name} Marks ={self.mark} INSTUTUE NAME ={Student.iName}",end=" ")

class PlacedStudent(Student):
    def __init__(self,rollno,name,mark,cName):
        super().__init__(rollno,name,mark)
        self.cName = cName
    def getCName(self):
        return self.cName
    def setCName(self,newCName):
        self.cName = newCName
    def display(self):
        super().display()
        print(f"CName = {self.cName}")

e1 = Student(1234 , "Om" , 75.9)
e2 = PlacedStudent(1233,"Rushi",99,"TCS")

e1.display()
print()
e2.display()
print()
#print(e2.getName())  

#e2.setRollno(234) #get the new or changing  rollno from the use
#e2.setName("Om")
#e2.setMark(65.98)

#e2.display() #This is used to print or display the def function in class student. 
#Student.iName
print(Student.sCount)
