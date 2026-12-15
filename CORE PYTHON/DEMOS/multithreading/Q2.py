#write a program to print no from 1 to 10 and A to Z using multithreading

from threading import Thread
import time

def number():
    for i in range(1,27):
        print(i)
        time.sleep(1)

def alpha():
    for i in range(65,91):
        print(chr(i))
        time.sleep(1)

t1 = Thread(target=number)
t2 = Thread(target=alpha)

t1.start()
t2.start()

t1.join()
t2.join()

#t1.setName("Thread1")
#print(f"Thread 1=",t1.getName())
#print(f"Thread 1=",t2.getName())

print(f"Thread 1= {t1.name}")
print(f"Thread 2={t2.name}")
t1.name = "Threading 1"
t2.name = "Threading 2"

print(f"Thread 1 = {t1.name}")
print(f"Thread 2 = {t2.name}")
