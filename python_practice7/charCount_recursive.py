def charCount(s,char):

    if len(s)<=0:
        return 0
    if s[0]==char:
        return 1 + charCount(s[1:],char)
    else:
        return charCount(s[1:], char)

print(charCount("aaaaaabneuyutw","u"))