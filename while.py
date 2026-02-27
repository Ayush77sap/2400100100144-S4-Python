#x=int(input("Enter the number"))
#i=1
#while i<=x:
 #   print(i*x)
  #  i+=1

# atm 
x=int(input("Enter the first number"))
y=int(input("Enter  the second number"))
while true:
    print("############+++#+++choices#########______")
    print("1.Addition")
    print("2.substraction")
    print("3.multiplication")
    print("4.division")     
    print("5.exit")
    choice=int(input("Enter your choice"))
    if choice==1:
        print("the addition is",x+y)
    elif choice==2:
        print("the substraction is",x-y)
    elif choice==3:
        print("the multiplication is",x*y)
    elif choice==4:
        print("the division is",x/y)
    elif choice==5:
        break
    else:
        print("invalid choice")
