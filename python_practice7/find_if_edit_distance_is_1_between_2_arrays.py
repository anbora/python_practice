def isEditOne(s1,s2):
    n=len(s1)
    m=len(s2)

    visited = [0]*28

    if abs(n-m)>1:
        return False
    for i in range(n):
        visited[ord(s1[i]) - ord('a')]=visited[ord(s1[i]) - ord('a')] + 1
    print(visited)
    for i in range(m):
        visited[ord(s2[i]) - ord('a')]=visited[ord(s2[i]) - ord('a')] - 1
    print(visited)

    count = 0
    print(visited)
    for i in visited:
        if i != 0 or i==-1:
            count = count + 1
        elif abs(i) >1:
            return False
    return count == 1


print(isEditOne("sgeeks","geekk"))
