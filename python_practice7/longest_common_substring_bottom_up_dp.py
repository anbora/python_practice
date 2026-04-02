def lcs(str1,str2):
    n=len(str1)
    m=len(str2)

#str1 is smaller one
    dp=[[0 for j in range(n+1)] for i in range(m+1)]

    print(dp)
    maxlength = 0

    for i in range(m+1):
        for j in range(n+1):
            if str1[j-1]==str2[i-1]:
                dp[i][j]=dp[i-1][j-1] + 1
                maxlength=max(maxlength,dp[i][j])
            else:
                dp[i][j]=0
    return maxlength

print(lcs("abgafh","pppopowhhgafvvvcabgaaa"))
