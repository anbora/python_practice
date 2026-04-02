str='Anirban bora'

L=[i for i in str ]

# remove all occurrences of 'a' and 'b' case insensitively

L[:]=[x for x in L if x.lower() not in ['a','b']]

str1=''.join(L)

print(L)
print(str1)

#remove vowels

vowel="aeiou"

L1=[]

[L1.append(x) for x in L if x.lower() not in vowel]

str2=''.join(L1)

print(str2)





