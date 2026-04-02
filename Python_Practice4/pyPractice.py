L=[25,57,34,98,88,109]
L.append(54)

L1 = []



for j in range(len(L)):
    min = 99999999999999
    for i in L:
        if i < min and i not in L1:
            min = i

    L1.append(min)

print(L1)

def print_index(L1):
    for i,j in enumerate(L1):
        if j == 54:
            print(i)

print_index(L1)