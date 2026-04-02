L=["ALABAMA","NEWYORK","OKLAHOMA","FLORIDA"]


vowel="aeiou"

L1=[]

for i in L:
    list1=list(i.lower())
    for v in vowel:
        while True:
            try:
                list1.remove(v)

            except:
                break

    L1.append(''.join(list1).upper())

print(L1)



