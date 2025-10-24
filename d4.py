"""def add(*a):
    return a
print(add(1,2,3,4,5))

def add(c,*a):
    return a
print(add(1,2,3,4,5))

def collect(**details):
    return details
a=collect(name="dileep",yos=3,id=2)
print(a)"""

#oops
"""class solution:
    #states(instance,variables)
    def __init__(self,name,price,ram):
        self.name=name
        self.price=70000
        self.RAM=16"""

#behaviours method:
"""class Laptop:
    var="intelcore"
    def __init__(self):
        self.name="lenovo"
        self.id=789
    def m1(self,name,id):
        self.name=name
        self.id=id
        print(name,id)


model=Laptop()
print(model.name,model.id)
print(model.var)
print(model.m1("dell",90))
"""

#1
"""class Student:
    nationality="indian"
    def __init__(self,name,branch,id):
        self.name=name
        self.branch=branch
        self.id=id
        print(Student.nationality)
    def display(self):
        print(self.name)
        print("hi")
s1=Student("ram","cse",89)
s1.display()
"""

#encapsulation
"""class Bank:
    def __init__(self):
        self.name="ram"
        self.amount=200
        self._password="11234"
    def setter(self,new_password):
        self._password=new_password
    def getter(self):
        return self._password
b=Bank()
print(b.name)
b.setter("234")

print(b.amount)
print(b.getter())
"""

class Instagram:
    def __init__(self):
        self.name="ram"
        self.id=200
        self._password="11234"
    def setter(self,new_id):
        self.id=new_id
    def getter(self):
        return self.id
b=Instagram()
print(b.name)
b.setter(234)

print(b.getter())

