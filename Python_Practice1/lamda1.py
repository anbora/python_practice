L1=[lambda x:x**2 for x in range(10)] #it creates a single lambda fn and calls it 10 times

print(L1)

L2=[(lambda y:y**2)(x) for x in range(10)] # it doesnt call 10 times ,instead it creates 10 diff lambda fn. 

print(L2)

f=lambda x:x**2

L3=[f(x) for x in range(10)]

print(L3)