#Given a positive integer N, the task is to rearrange the digits of the given integer such that the integer becomes a power of 2.

import itertools


def reorderedPowerOf2(a):
    all=list(itertools.permutations(a))
    print(all)
    for x in all:
        n = int("".join(x))
        #print(n)
        if not n&(n-1):
            return n
    return -1


# Driver Code
if __name__ == '__main__':
    n = 2003
    a = [i for i in str(n)]

    print(reorderedPowerOf2(a))