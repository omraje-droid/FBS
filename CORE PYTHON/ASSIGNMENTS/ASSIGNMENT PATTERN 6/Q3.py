


for i in range(0,4):
    num = 1
    for j in range(0,5):

        print(num, end=" ")
        num = num * (i - j) // (j + 1)
    print()
