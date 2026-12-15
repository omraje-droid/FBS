#write a progman to print square and cube of number by using multitreading?
from time import sleep
from threading import Thread

def findCube(num):
    print(f"Cubn = {num ** 3}")
    sleep(1)
def findSqr(num):
    print(f"Squre ={num ** 2}")
    sleep(1)

t1 = Thread(target=findCube, args=(6,))
t2 = Thread(target=findSqr, args=(7,))

t1.start()
t2.start()
