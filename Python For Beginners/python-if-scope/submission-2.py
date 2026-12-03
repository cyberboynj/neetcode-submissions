def pay_bill(balance: int, bill: int) -> int: # declaring the pay bill function 
    if balance >= bill: # action 1 of function
        balance -= bill # or /2action from 1 
    return balance 

# do not modify below this line
print(pay_bill(100, 50))
print(pay_bill(100, 100))
print(pay_bill(100, 150))