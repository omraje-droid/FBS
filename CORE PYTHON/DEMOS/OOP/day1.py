class Employee:
    def __init__(self,id,name,sal):
        self.id = id
        self.name = name
        self.sal = sal

    def display(self):
        print(f"ID = {self.id} Name = {self.name} Sal = {self.sal}")
e1 = Employee(12,"Om",1234)
e2 = Employee(14,"Rahul",234221)
e1.display()
e2.display()