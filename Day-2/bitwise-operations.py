a=0b1010 # 10 binary value 
b=0b1101 # 13 binary value
c=a&b 
print(c) # display integer value of both a and b store with c
print(bin(c)) # display result of binary values

print("\nOR\n")
d=a|b
print(d)
print(bin(d))

print('\n not \n')
e=~a
print(e)
print(bin(e))

print("\n X-OR \n")

f=a^b
print(f)
print(bin(f))

print("\nLeft Shift\n")

g=a<<2
print(g)
print(bin(g))

print("Right Shift")
h=a>>3
print(h)
print(bin(h))