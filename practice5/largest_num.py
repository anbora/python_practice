def largest(n):

    stringNum = str(n)

    L = [0]*10

    for i in range(len(stringNum)):
        L[int(stringNum[i])] = L[int(stringNum[i])] + 1


    res = 0
    m = 1

    for i in range(10):
        while L[i] > 0:
            res = res + (i*m)
            L[i] = L[i] - 1
            m = m*10
    return res

print(largest(2374107))



