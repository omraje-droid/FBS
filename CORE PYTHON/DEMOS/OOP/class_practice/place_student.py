class Place:
    def __init__(self,frn,name,cName,batch):
        self.frn = frn
        self.name = name
        self.cName = cName
        self.batch = batch
    def getFrn(self):
        return self.frn
    def setFrn(self,newFrn):
        self.frn = newFrn
    def getName(self):
        return self.name
    def setName(self,newName):
        self.name = newName
    def getCName(self):
        return self.cn
    def setCn(self,newCName):
        self.cName = newCName
    def getBatch(self):
        return self.batch
    def setBatch(self,newBatch):
        self.batch = newBatch
    def __del__(self):
        self.cn = None
        print(self.cn)   
    @staticmethod

    def login():
        print("Login successful !!!")

    def display(self):
        print(f"FRN:{self.frn} ,Name:{self.name} ,Compny Name: {self.cName},Batch: {self.batch} ")

p1=Place(1234,"Om Deshmane","NEXANOVA","2026P010")

p1.login()
p1.display()
