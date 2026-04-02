str='acaacacagfdac'
s=len(str)
sub='aca'
k=len(sub)
count=0
for i in range(s-k+1):
    print(i)
    if str[i:i+k]==sub:
        print('i am %d',i)
        #i=i+k
        print('he',i)
        #count++ integers are immutable ..
        count+=1
        #pass
print(count)    