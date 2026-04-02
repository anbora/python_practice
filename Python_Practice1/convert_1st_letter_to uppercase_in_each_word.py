



def upperrrr(s):
    list=s.split() #Default: splits on whitespace and split() returns a list of substrings.
    print(list)
    list1=[]

    for word in list[:]:
        word=word[0].upper()+word[1:] #'strings are immutable'
        #list1[len(list1):]=word
        list1.append(word)
        
        print(word)
    return ' '.join(list)
c=upperrrr('python rocks')
print(c) 
a='anirban bora'
list2=a.split()
print(list2)  

try:

    list2[len(list2):]=rockzz
except NameError as e:
    print(e)

print(list2) 