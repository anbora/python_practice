def reverseNum(n):
    x = str(n)
    y = ''
    for i in x:
         y = i + y
    return y


def isPalindrom(n):

    return str(n) == reverseNum(n)

def findPalindrom(n):

    if isPalindrom(n):
        #print(n)
        return n
    else:
        x = int(reverseNum(n))
        a = x + n
        #print(a)
        return findPalindrom(a)


print(findPalindrom(1234))