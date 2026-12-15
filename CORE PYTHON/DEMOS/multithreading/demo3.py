from threading import Thread,Lock
from time import sleep

class Bank:
    balance = 1000
    lock = Lock()
    def withdraw(self,amount):
        Bank.lock.acquire()
        if Bank.balance >= amount:
            print(f"Processing withdrawal of{amount}")
            old_balance = Bank.balance
            Bank.balance = old_balance-amount
            print(f"Withdrawal of {amount}successful")
        else:
            print(f"Insufficient balance for {amount}")
        Bank.lock.release()

b = Bank()
t2 = Thread(target=b.withdraw,args=(700,))
t1 = Thread(target=b.withdraw,args=(500,))

t1.start()
t2.start()

t1.join()
t2.join()
print(f"Final balance {Bank.balance}")
