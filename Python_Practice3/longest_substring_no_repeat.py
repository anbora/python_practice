def longestUniqueSubsttr(str):
    n = len(str)
    res = 0


    for i in range(n):
        L = [0] * 256
        for j in range(i,n):
            if L[ord(str[j])] == True:
                break
            else:
                L[ord(str[j])] = True
                res=max(res, j-i+1)
    return res







str = "anirban"
print("The input is ", str)

len = longestUniqueSubsttr(str)
print("The length of the longest "
      "non-repeating character substring is ", len)