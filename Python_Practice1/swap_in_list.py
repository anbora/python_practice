
s1="india love we"
print(s1)

L=s1.split()

a,b=L.index('india'),L.index('we')

L[a],L[b]=L[b],L[a]

print(L)

s=" ".join(L)

print(s)