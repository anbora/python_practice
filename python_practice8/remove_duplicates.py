def rem_dup(n):
    L=[]
    d = {}
    for i in n:
        if i not in d:
            L.append(i)
            d[i] = True

    return ''.join(L)

print(rem_dup('qwhdfhgfqertyy'))


