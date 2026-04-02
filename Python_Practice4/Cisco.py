def f(x):
    def f1(a,b):
        print("hello")
        if b == 0:
            print("NO")
            return
        return f(a,b)
    return f1

@f
def f(a,b):
    return a%b

f(4,0)

x='abcd'
for i in range(len(x)):
    x[i].upper()

print(x)

a=list((45,)*4)
print((45)*4)
print(a)


l1=[2,4,6,8]
l2=[1,2,3]

l1=l2
l1.append(4)
print(l2)
print(l1)


import re

print(re.split(r'(n\d)=','n1=3.1,n2=5,n3=4.565'))


f = lambda x:bool(x%2)
print(f(20),f(21))