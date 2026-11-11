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
        print(f"ID ={self.id} Name ={self.name} Sallary ={self.sal}",end=" ")

    def calSal(self):
        print("Final sallaryof Employee=",self.sal)
class Hr(Employee):
    def __init__(self,id,name,sal,com):
        super().__init__(id,name,sal)
        self.com = com
    
    def getcom(self):
        return self.com

    def setcom(self,newCom):
        self.com =newCom

    def calSal(self,):
        print(f"Commition = {self.sal + self.com}")
e1 = Employee(123,"Rahul",40000)
h1 = Hr(234,"Om",50000,345)


#e1.display()
h1.display()
h1.calSal()
e1.calSal()

#print(e1.getId())
#e1.setName("Om")
#print(e1.getName())

#e1.display()
