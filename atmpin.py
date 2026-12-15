# ATM  MACHINE CODE 

ballance=10000
pinu=0
pin=7597
a=int(input(print("PRESS 1 FOR BALLANCE ENQUIRAY :-\n PRESS 2 FOR BALLANCE WITHDRAW:-\n PRESS 3 FOR BALLANCE DEPOSITE:- ")))
if a==1:
    pinu=int(input(" ENTER A YOUR PIN "))
    if pin==pinu:
        print(f"YOUR AVILLABE BALLANCE IS:-{ballance}") 
    else:
        print("YOUR PIN IS INCOORECT PLZ TRY AGAIN")
    
if a==2:
    pinu=int(input(" ENTER A YOUR PIN "))
    if pin==pinu:
        w=int(input("ENTER A AMOUNT FOR WITHDRAW "))
        ballance=ballance-w
        print(f"WITHDRAW SUCCEFULL \n  YOUR AVIILABE BALLANCE IS {ballance}")
    else:
        print("YOUR PIN IS INCOORECT PLZ TRY AGAIN")

if a==3:
    pinu=int(input(" ENTER A YOUR PIN "))
    if pin==pinu:
        w=int(input("ENTER A AMOUNT FOR DEPOSITE "))
        ballance=ballance+w
        print(f"DEPOSITE SUCCEFULL \n  YOUR AVIILABE BALLANCE IS {ballance}")
    else:
        print("YOUR PIN IS INCOORECT PLZ TRY AGAIN")
    
