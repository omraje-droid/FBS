num = 1
for i  in range(1,6):
    for j in range(1,6-i):
        print(" ",end=" ")

    for j in range(i):
        print(num,end=" ")
        

    for j in range(i-1):
        print(num,end=" ")
        
        
    print( )
