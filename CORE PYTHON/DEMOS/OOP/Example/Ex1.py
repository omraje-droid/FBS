class Medical:

    def __init__(self,id,name,sal):
        self.id= id
        self.name =name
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
    def setSal(self,newSal):
        self.sal = newSal


    def display(self):
        print(f"ID = {self.id} Name = {self.name} Sallary = {self.sal}")
    

m1 = Medical(123,"Om",90000)
m1.display()