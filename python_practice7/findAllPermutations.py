#https://www.youtube.com/watch?v=GuTPwotSdYw
def swap(s: str,x,y):
    return s.replace(x,'_').replace(y,x).replace('_',y)



def permute(s, l, r):
    if l == r:
        print(s)
    else:
        for i in range(l,r+1):
            new_str=swap(s,s[l],s[i])
            permute(new_str,l+1,r)
            #swap(new_str, s[l], s[i]) #backtrack

def findPermute(str):
    n=len(str)
    permute(str,0,n-1)

print(findPermute("abc"))

#swap("abcd","a","c")



