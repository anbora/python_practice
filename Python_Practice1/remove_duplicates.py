a='cgchggvhghhghjgjhgjytrtrereweretyy'
L=[]
seen=set()

for i in a:
    if i not in L:
        #seen.add(i)
        L.append(i)
#print seen
print(L)        
L=''.join(L)        

print(L)


