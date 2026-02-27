balance=50000
acc=12345
pas=1234
account=int(input("Enter your account number"))
password=int(input("Enter your password"))
if account==acc and password==pas:
    print("welcome to atm machine")  
for i in range(1,14):
    print("********************")
    print("1.check balance")
    print("2.withdraw") 
    print("3.deposit")
    print("4.exit")
    print("********************")
    choice=int(input("Enter your choice"))      
    if choice==1:
        print("your balance is",balance)
    elif choice==2:
        amount=int(input("Enter the amount to withdraw"))
        if amount<=balance:
            balance=balance-amount
            print("withdraw successful")
            print("your current balance is",balance)
        else:
            print("insufficient balance")
    elif choice==3:
        amount=int(input("Enter the amount to deposit"))
        balance=balance+amount
        print("deposit successful")
        print("your current balance is",balance)
    elif choice==4:
        print("thank you for using atm machine")
        break
    else:
        print("invalid choice")