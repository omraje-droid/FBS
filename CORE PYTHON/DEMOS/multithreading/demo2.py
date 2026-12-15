from threading import Thread
from time import sleep
class demo:
    def fun1(self):
        for i in range(5):
            print("I am from function 1")
            sleep(1)

    def fun2(self,name):
        for i in range(5):
            print("I am from function 2",name)
            sleep(1)

d = demo()

t1 = Thread(target=d.fun1)
t2 = Thread(target=d.fun2,args=("om",))

t1.start()
t2.start()