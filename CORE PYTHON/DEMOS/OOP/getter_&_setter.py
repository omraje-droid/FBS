class Employee:
    def __init__(self,id,name,sal):
        self.id = id
        self.name = name
        self.sal = sal

    def getId(self):
        return self.id
    def setId(self,newId):
        self.id = newId

    def getName(self):
        return self.name
    def setName(self,newName):
        self.name = newName

    def getSal(self):
        return self.sal
    def setSal(self,NewSal):
        self.sal = NewSal

    def display(self):
        print(f"ID ={self.id}")
        print(f"\nName ={self.name}")
        print(f"\nSallary ={self.sal}")

e1 = Employee(123,"Rahul",40000)
e2 = Employee(234,"Om",50000)


#e1.display()
#e2.display()
print(e1.getId())
e1.setName("Om")
print(e1.getName())

e1.display()
