"""Tom is a string freak. He has got sequences of  n words to manipulate. If in a sequence, two same words come together then he’ll destroy each other. He wants to know the number of words left in the sequence after this pairwise destruction."""


pa = input()
#string = input().strip(" ").split(" ")
#print(string)
L = [x for x in input().strip().split(" ")]
print(L)
stack = []
print(type(stack))
    #stack.append(string[0])
for i in range(len(L)):
    if(len(stack)<1):
        stack.append(L[i])
    elif(stack[-1]==L[i]):
        stack.pop()
    else:
        stack.append(L[i])
print(len(stack))


