L=['ani','bani','kaani','kritunga']

for w in L: #if we dnt give break,it ll run for infinite times and cpu usage will reach 100% and also the physical space
    #print(w)
    if w[0]=='k':
        L.insert(0,w)
        
        break
print(L)  

L1=['ani','bani','kaani','kritunga']
for w in L1[:]:  #to get rid of above prblm, we take a slice of the list starting after the inserted element
    if w[0]=='k':
        for i in range(2):
             L1.insert(0,w)
        
print(L1)       
    
