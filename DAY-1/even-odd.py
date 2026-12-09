n=int(input("Enter the number:"))

if (n&1==0):
        print("Even Number")
else:
        print("Odd Number")
        
        
'''
solve n&1 
suppose giving the number n=11

11 number convert into binary == 1011
1 binary is 0001

1011
0001
-----
0001       (every odd element last bit is 1 and even bit is 0)

'''
