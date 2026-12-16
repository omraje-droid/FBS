#f=open("abcd.txt","r+")
#print(f.read())
#print(f.tell()) #use to print exact position of curser.
#f.seek(10)
#print(f.tell())
#f.write("\n I am om.")


with open("abcdf.txt","w+") as f:
    f.writelines(["I am good in python","\nI am good in DSA"])
    print(f.tell())
    f.seek(0)
    d=f.read()
    print(d)