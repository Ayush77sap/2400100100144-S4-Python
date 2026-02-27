message=input("Enter a message: ")
ch=input("Enter a character to search: ")
count=0 
for i in message:
    if i==ch:
        count=count+1
print("The character",ch,"appears",count,"times in the message.")
 