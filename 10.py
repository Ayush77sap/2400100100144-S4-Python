string=input("Enter patern like a2b3")
result=""
for i in range(0,len(string),2):
    ch=string[i]
    freq=int(string[i+1])
    result+=ch*freq
print(string)
print(result)