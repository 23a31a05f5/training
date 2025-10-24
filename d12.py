"""import math
a=56.8
b=13.6
c=a/b
print(math.floor(c))"""

#arithmatic operators
"""a = int(input("Enter Value:"))
b=int(input("Enter the value:"))
print(a+b)
print(a-b)
print(a*b)"""

#grade checker
"""marks=int(input("Enter the marks:"))
if marks>=90 and marks<=100:
    print("Grade a")
elif marks>=80 and marks<90:
    print("Grade b")
elif marks>=70 and marks<80:
    print("Grade c")
elif marks>=60 and marks<70:
    print("Grade d")
else:
    print("Fail")"""
    
    
#swapping two numbers without third variable method 1
"""a=10
b=6
print("Before:",a,b)
a=a+b 
b=a-b 
a=a-b
print("After:",a,b)"""
#method 2
"""a,b=6,4
a=a^b
b=a^b
a=a^b
print(a,b)"""

#covert integer to binary
"""a=20
bin_id=" "
while a>0:
    r=a%2
    bin_id=str(r)+bin_id
    a=a//2
print(bin_id)"""

#covert binary to integer
"""bin_str='1011'
decimal=0
for i in range(len(bin_str)):
    digit=int(bin_str[-(i+1)])
    decimal+=digit*(2**i)
print(decimal)"""

#print pattern using single for loop
#for i in range(5):
#    print(5*"*")

#pattern using for loops
#for i in range(6):
#   print(i*"*")
#for i in range(1,6):
#   print((5-i)*" "+i*"*")
"""for i in range(1,6):
    print(i*" ",(6-i)*"*")"""
#for i in range(6):
#    print((5-i)*" "+i*"* ")
for i in range(1,6):
    print(i*"*")
for i in range(1,5):
    print(i*" ",())


