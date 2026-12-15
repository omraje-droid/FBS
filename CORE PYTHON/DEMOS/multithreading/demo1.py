from time import sleep 
from threading import Thread

class demo1(Thread):
    def run(self):
        for i in range(4):
            print("Om")
            sleep(1)

class demo2(Thread):
    def run(self):
            for i in range(4):
                print("Shivraj")
                sleep(1)

t1 = demo1()
t2 = demo2()

#t1.run()
#t2.run()     #starting the execution

t1.start()   # will call the run to execute
t2.start()

t1.join() #will join the sentece or othe at the end after run will exectuion
t2.join()

print("I am from main thread")