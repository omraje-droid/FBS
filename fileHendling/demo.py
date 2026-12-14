#f=open("abc.txt","r")
#d=f.read()
#d=f.readline()
#d=f.readlines()
#print(d)

f=open("abcd.txt",'w')
f.write("We are from FBS")
f.writelines(["We are student of FBS \n","We are study about core python."])

f=open("abcd.txt",'a')
f.write("\n We learn the Aapend metod.")
#f=open("abcd.txt","r")
#d=f.read()
#print(d)

with open("abcd.txt",'r') as f:
    print(f.read())
#try:
#    with open("abcd1.txt",'r') as f:
#        print(f.read())
#except Exception as e:
#    print(e)