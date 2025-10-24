#print sum upto 50 using for
"""sum=0 
for i in range(1,51):
    sum+=i
print(sum)"""

#print sum upto 50 using while
"""i=1 
sum=0
while(i<=50):
    sum+=i
    i+=1
print(sum)"""

#printing even
"""for i in range(2,101,2):
    print(i)"""

#print sum of even for
"""sum=0
for i in range(1,101): 
    if i%2==0:
        sum+=i
print(sum)"""

#print sum of even while
"""sum=0          
i=1
while i<=100:
    if i%2==0:
        sum+=i
    i+=1
print(sum)""" 

#print sum of odd num for
"""sum=0
for i in range(1,100,2):
    sum+=i
print(sum)""" 
# 1 to 100 using while
"""i=1
while i<=100:
    print(i)
    i+=2""" 

#both even and odd sum
"""even_sum=0
odd_sum=0
for i in range(101):
    if i%2==0:
        even_sum+=i
    else:
        odd_sum+=i
print("even_sum:",even_sum,"odd_sum:",odd_sum)"""

#divisible by both 3 and 5
"""for i in range(101):
    if i%5==0 and i%3==0:
        print(i)"""

#2 table
"""for i in range(11):
    print("2*",i,"=",2*i)"""

#even-odd
"""even_sum=0
odd_sum=0
for i in range(101):
    if i%2==0:
        even_sum+=i
    else:
        odd_sum+=i
print(even_sum-odd_sum)"""

#print(complex(5,6))
"""for  i in range(20,0,-1):
    print(i)"""

#greatest common divisor
"""a,b=30,60
res=min(a,b)
for i in range(res,1,-1):
    if a%i==0 and b%i==0:
        print(i)
        break"""


