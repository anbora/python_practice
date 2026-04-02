def longestCommonPrefix(strs):
    if not len(strs):
        return ''

    l=list(zip(*strs))
    print(l)
    prefix = ""
    for i in l:
        print(i)
        if len(set(i)) == 1:
            prefix += i[0]
        else:
            break
    return prefix

strs = ["flower","flow","flight"]

print(longestCommonPrefix(strs))