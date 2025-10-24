"""a=5
print(float(a))
b=7.89
print(int(b))
c=9.8765
print(round(c,2))
print(c)
a="1011"
print(int(a,2))
e=5
print(id(e))
e=7
print(id(e))"""

#1print 1 to 10 using for loop
#for i in range(1,11):
#  print(i)

#2print 1 to 10 usinf while loop
#i=1
#while i<=10:
#   print(i)
#    i+=1

#3 print num from 10 t0 1 using for loop
"""for i in range(10,0,-1):
    print(i)"""

#4 print num from 10 to 1 using while loop
"""i=10
while(i>=10):
    print(i)
    i-=1"""
#5 print even from 1 to 20 for loop
#for i in range(2,21,2):
#   print(i)
#6 print even using while loop
"""i=2
while (i<=20):
    print(i)
    i+=2
j=1
while(j<=20):
    if j%2==0:
        print(j)
    j+=1"""


#7 print sum of num from 1 to 100 using while
"""i=1
sum=0
while i<=100:
    sum=sum+i
    i+=1
print(sum)"""

#8 print product of  num from 1 to 10
"""prod=1
for i in range(1,11):
    prod=prod*i
print(prod)"""

#9 count the number of digits in a given number
"""s=1234
count=0
while s>0:
    rem=s%10
    count+=1
    s=s//10
print(count)"""

#10 sum of the digits in a number
"""s=987654321
sum=0
while s>0:
    rem=s%10
    sum=sum+rem
    s=s//10
print(sum)"""

# 11 reverse of a given number using loop
"""s=56748
temp=0
while s>0:
    rem=s%10
    temp=temp*10+rem
    s=s//10
print(temp)"""

# 12 print all numbers between 1 to 100 that are divisible by 5
"""for i in range(1,101):
    if i%5==0:
        print(i)"""

# 13 print all numbers between 1 to 100 that are divisible by 3 and 5
"""i=1
while i<=100:
    if i%5==0 and i%3==0:
        print(i)
    i+=1"""

#14 find factorial of a number
"""n=int(input("enter:"))
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)"""

#15 find fibonnaci series upto n terms
"""n=int(input())
a=0
b=1
print(a,b,end=" ")
for i in range(n):
    c=a+b
    print(c,end=" ")
    a,b=b,c"""


# 16 count how many even and odd digits are in anumber
"""n=int(input())
even=0
odd=0
while n>0:
    r=n%10
    if r%2==0:
        even+=1
    else:
        odd+=1
    n=n//10
print("even count",even)
print("odd count",odd)"""

# 17 find the largest digit of a number
"""n=int(input())
max=0
while n>0:
    r=n%10
    if(r>max):
        max=r
    n=n//10
print(max)"""

#18 find the smallest digit in anumber
"""n=int(input())
min=9
while n>0:
    r=n%10
    if(r<min):
        min=r
    n=n//10
print(min)"""

#19 calculate the power of a num without using the ** operator
"""base=int(input())
exponent=int(input())
res=1
i=1
while i<=exponent:  for i in range(exponent):
    res=res*base
    i+=1
print(res)"""

#20 check whether it is palindrome or not
"""n=121
i=n
temp=0
while n>0:
    rem=n%10
    temp=temp*10+rem
    n=n//10
if i==temp:
    print("palindrome")
else:
    print("Not palindrome")"""

#21 find each character in a string
"""a="dileep"
print(a[0:])
for i in a:
    print(i)"""
 
#22 count vowels and consonants in astring
"""a="kdileep"
vowel_count=0
conso_count=0
vl=['a','e','i','o','u']
for i in range(len(a)):
    if a[i] in vl:
        vowel_count+=1
    else:
        conso_count+=1
        
print("vowels:",vowel_count,"consonent:",conso_count)"""

#23 reverse a string using for loop
"""s="peelidk"
for i in range(len(s)-1,-1,-1):
    print(s[i],end="")"""


#24 count uppercase and lowercase letters in astring
"""s="StuDyiNg"
lc=0
uc=0
for i in range(len(s)):
    asc=ord(s[i])
    if asc>=65 and asc<=90:
        uc+=1
    elif asc>=97 and asc<=122:
        lc+=1
print("Upper:",uc,"Lower:",lc)"""

#25 check if a string is a palindrome
"""s="peelid"
res=s[::-1]
if res==s:
    print("palindrome")
else:
    print("Not palindrome")"""


#26 print only the vowels in astring
"""s="stjkfhgierfhkmnsdbaieouioaing"
vl=['a','e','i','o','u']
cl=[]
for i in range(len(s)):
    if s[i] in vl:
        print(s[i])
    elif s[i] not in vl:
        cl.append(s[i])
print(cl)"""

#27 find the no of spaces,digits,special char in a string
"""s="st ud % &99(0(yinhg"
sc,dc,spc=0,0,0
for char in s:
    if char==" ":
        sc+=1
    elif 48<=ord(char)<=57:
        dc+=1
    elif 32<=ord(char)<=47:
        spc+=1
print(sc,dc,spc)"""

#28 remove vowels from a string using a loop
\
"""s="appaeioule"
res="" 
for i in s:
    if i not in "aeiouAEIOU":
        print(i,end="")"""

#29 print every second character of a string
"""s="studying"
for i in range(1,len(s),2):
    print(s[i])"""

#30 right angle triangle
"""for i in range(5):
    for j in range(i+1):
        print("*",end="")
    print()"""

#31 inverted right angle triangle
"""n=5
for i in range(n):
    for j in range(n-i):
        print("*",end="")
    print()"""

#print a pyramid patern
n=5
for i in range(n):
    for j in range(n-i):
        print(" ",end="")
    for j in range((2*i-1)):
        print("*",end="")
    print()
    

