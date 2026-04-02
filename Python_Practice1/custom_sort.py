L=['aaaaz','bbbr','ccccccco','d']

#sort by in built function length

L2=sorted(L,key=len)
print(L2)

#sort by user defined Function
#lets sort by last character of every_string

def last_char(s):
    return s[-1]

L3=sorted(L,key=last_char) #retunrs a new list object
print(L3)

print(L)

