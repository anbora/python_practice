dict ={ 'key1':1,
        'key2':5,
        'key3':3,
        'key':2

    }

L=dict.keys()

print(L)

key_list=list(dict)

print(key_list)

d = [(L, i) for i, L in enumerate('abcdefg')]



print(d[0])
d1 = ((L, i) for i, L in enumerate('abcdefg'))
print(d)
print(d1)
print(d1.next())
print(d1.next())


tup=(0,1,2,3,4)

print(tup[1])


