n=int(input("Enter the Number:"))
pos=int(input("Enter pos:"))
bit=int(input("Enter bit:"))

if (bit==1):
        n=n | (1<<pos)
        print(n)
elif (bit==0):
        n=n&(~(1<<pos))
        print(n)
else:
        print("Invalid bit")
        
                