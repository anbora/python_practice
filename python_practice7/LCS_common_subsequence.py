def lcs(str1,str2):
    n=len(str1)
    m=len(str2)

#str1 is smaller one
    dp=[[0 for j in range(n+1)] for i in range(m+1)]

    print(dp)
    maxlength = 0

    for i in range(1,m+1):
        for j in range(1,n+1):
            if str1[j-1]==str2[i-1]:
                dp[i][j]=dp[i-1][j-1] + 1
            else:
                dp[i][j]=max(dp[i-1][j],dp[i][j-1])
    print(dp)
    return dp[m][n]

print(lcs("abgafh","pvvcabgaaafklh"))