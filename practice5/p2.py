def pairs(l,size,sum):
    s= set()

    for i in range(size):
        x = sum - l[i]
        if x not in s:
            s.add(l[i])
        else:
            return (l[i],x)






A = [1, 4, 45, 6, 10, 8]
n = 16
z=pairs(A, len(A), n)
print(z)