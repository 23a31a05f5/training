"""a=[1,2.54]
print(a)
print(type(a))
a.append(50)
print(a)
a.pop()
print(a)
a.pop(1)
print(a)
a.insert(1,4.56)
print(a)
a.remove(4.56)
print(a)
b=[3.45,89,0,-5]
c=b+a
print(c)
b.extend(a)
print(b)
b.sort()
print(b)
d=sorted(b,reverse=True)
print(d)"""

"""a=[1,3.45,67,5,-1,0,34,67]
print(a)
a[1]=89
print(a)
#slicing
print(a[0:])
print(a[1:4])
print(a[::1])
print(a[0:5:2])
print(a[::-1])

b=[8,9]*10
print(b)"""

"""a=[[1,2],[3.4]]
c=list(a)
print(a)
print(c)
a.append([2,4,5])#add list to the list
print(a)
a[2][0]=10
print(a)"""


#TUPLES
"""a=(1,20,45)
print(a)
print(type(a))
print(list(a))
b=([1,2],[3,4])
print(b)"""


#SETS
"""a={1,2,3,4,5}
print(type(a))

a.add(6)
print(a)
a.remove(6)
print(a)"""

#DICTIONARY
"""a={"name":"samantha","id":1,"age":35}
print(a)
print(type(a))
print(a["name"])
a["add"]="ptp"
print(a)
a["age"]=19
print(a)"""


#1 create a list of 5 numbers and print their sum
"""a=[1,3,56,8.90,790]
sum=0
for i in a:
    sum+=i
print(sum)"""

#find smallest and greatest in a list #"float('inf')"consider by the system
"""s=[1,10,100,-1,0]#min(s) and max(s)
max=s[0]
min=s[0]
for i in range(1,len(s)):
    if s[i]>max:
        max=s[i]
    if s[i]<min:
        min=s[i]
print(max,min)"""

#Reverse a list without using reverse method
"""a=[0,9887,-98,76]
c=[]
print(a[::-1])
for i in range(len(a)-1,-1,-1):
    c.append(a[i])
print(c)
for item in a:
    c.insert(0,item)
print(c)"""

#remove duplicates from a list
"""a=[1,3,4,6,3,2,1]
b=[]
for i in a:
    if i not in b:
        b.append(i)
print(b)"""

#count how many times each element apperas in a list
"""s=[1,2,3,3,4,5,1]
b={}
for i in s:
    if i not in b:
        b[i]=1
    else:
        b[i]+=1
print(b)"""

#Find the second largest in alist
"""s=[1,346,3,7,6,254]
lar=float('-inf')
sec=float('-inf')
for i in s:
    if i>lar:
        sec=lar
        lar=i
    elif i>sec and i !=lar:
        sec=i
print(lar,sec)"""


#FUNCTIONS

"""def div(a,b):
    c=a/b
    print(round(c,2)) 
div(4,2)"""

"""def fibanocci(n):
    if n==0 or n==1:
        return n
    else:
        return fibanocci(n-1)+fibanocci(n-2)
r=fibanocci(5)
print(r)
"""
#merge two lists and remove duplicates
"""a=[1,2,3]
b=[10,20,1]
def merge(a,b):
    a.extend(b)
    d=[]
    for i in a:
        if i not in d:
            d.append(i)
    print(d)
merge(a,b)
"""
#check if a list is palindrome or not
"""a=[1,2,72,1]
def pali(a):
    b=a[::-1]
    if a==b:
        print("palindrome")
    else:
        print("not palindrome")
pali(a)
"""
#find common elements betwwen two lists
"""s=[1,2,3,4]
a=[20,3,4]
c=[]
def common(num1,num2):
    for i in range(len(num1)):       #for i in l1:
        for j in range(len(num2)):      #if i in l2:
            if num1[i]==num2[j]:
                c.append(num1[i])
    print(c)
common(s,a)
"""

#square every element in alist using aloop
"""s=[1,2,3,4,5]
def sq(nums):
    c=[i*i for i in nums]
        
    print(c)
sq(s)"""

#program to print even and odd seperatly in two lists
"""s=[1,2,3,4,5,6,7,8,9]
c=[]
d=[]
def sepe(nums):
    for i in nums:
        if i%2==0:
            c.append(i)
        else:
            d.append(i)
    print("even:",c,"odd:",d)
sepe(s)"""

#rotate a list by k elements to the right
"""s=[1,2,3,4,5]
k=3
def rotate(nums,k):
    k=k%5
    t=len(nums)-k
    print (nums[t:]+nums[:t])
rotate(s,k)"""


#replace negative numbers with zero
"""s=[-23,89,6,-98,-4]
def replace(nums):
    for i in range(len(nums)):    # c=[0 if x<0 else i for i in nums]
        if nums[i]<0:
            nums[i]=0
    print(s)
replace(s)
"""

#length of the tuple 
"""s=(1,3,7656,46,6)
def leng(nums):
    count=0
    for i in s:
        count+=1
    print(count)
leng(s)"""

#concatenate two tuples and print the result
"""s=(1,4,5,3,6)
l=(3,6,5)
def con(s,l):
    d=(s+l)
    print(d)
con(s,l)"""

#find max and min value in a tuple
"""s=(8,4,976,8,0,5)
def mm(s):
    max=float("-inf")
    min=float("inf")
    for i in range(1,len(s)):
        if s[i]>max:
            max=s[i]
        elif s[i]<min:
            min=s[i]
    print(max,min)
mm(s)"""

#create a nested tuple and access inner element
s=((1,2,3),(5,6))
print(s[0][1])
