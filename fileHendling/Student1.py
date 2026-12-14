class Student:
    def __init__(self,name,mark):
        self.name = name
        self.mark = mark

    def getName(self):
        return self.name 
    def setName(self,Newname):
        self.name = Newname

    def getName(self):
        return self.mark
    def setName(self,Newmark):
        self.mark = Newmark

    def __str__(self):
        return f"{self.name}\t{self.mark}"

s1 = Student("Om", 85)
s2 = Student("shivraj",80)
s3 = Student("akshay",90)

student=[s1,s2,s3]

n = len(student)

for i in range(n):
    for j in range(0,n-i-1):
        if student[j].mark > student[j+1].mark:
            student[j],student[j+1] = student[j+1],student[j]

f = open("Student1.txt","w")

for student in student:
    f.write(student.name + ' '+str(student.mark)+"\n")


try:
    with open("Student1.txt", "r") as f:
        data = f.read()
        print(data)

except Exception as e:
    print("Error:", e)

finally:
    print("File operation completed.")