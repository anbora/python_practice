# reverse words in place

def rev_words(n):
    res = ''
    w = ''
    for i in n:

        if i != " ":
            w = i + w
            # print("w is :"+w)
        else:
            res = res + w + ' '
            w = ''
  
    res = res + w
    return res

print(rev_words("happy day"))
