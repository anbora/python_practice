#Given a number K of length N, the task is to find the smallest possible number that can be formed from K of N digits by swapping the digits any number of times.
def smallestPoss(k,N):
    x = ''
    l = [0]*10

    for i in range(N):
        l[ord(k[i]) - 48] = l[ord(k[i]) - 48] + 1

    for i in range(1,10):
        for j in range(l[i]):
            x = x + str(i)
    return x



if __name__ == '__main__':
    N = 8
    K = "30300124"

    print(smallestPoss(K, N));