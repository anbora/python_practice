l = [['40', '20', '10', '30'], ['20', '20', '20', '20', '20', '30', '20'], ['30', '20', '30', '50', '10', '30', '20', '20', '20'], ['100', '100'], ['100', '100', '100', '100', '100'], ['100', '100', '100', '100']]

#convert all these elements to int Value

l1=[[int(y) for y in x] for x in l]

print(l1)

#now suppose you want to covert elements to int as well as flatten them

l2=[[int(y)] for x in l for y in x] #in case of multiple for loop, it executes from left to right

l3=[int(y) for x in l for y in x]

print(l2)

print(l3)
