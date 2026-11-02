#e. x - x2/3 + x3/5 - x4/7 + .... to n terms

x = int(input("Enter x value:"))
n = int(input("Enter the n number of term:"))

total = 0
i = 1
while (i<=n):
    if (i == 1):
      term = x / i
      total = total + term

    elif(i%2 == 0):
       term = (x ** i)/ (2*i-1)
       total = total - term
    
    else:
       term = (x ** i)/(2*i-1)
       total = total + term

    
    i+=1

print("Sum of series:",total)
