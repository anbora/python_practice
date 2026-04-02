L=[1,2,4,5,6,2,1]


k = [x for x in set(L) if L.count(x) > 1]
print(k)