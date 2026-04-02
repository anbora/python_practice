l=['Jellicle', 'Cats', 'are', 'black', 'and', 'white,', 'Jellicle', 'Cats', 
 'are', 'rather', 'small;', 'Jellicle', 'Cats', 'are', 'merry', 'and', 
 'bright,', 'And', 'pleasant', 'to', 'hear', 'when', 'they', 'caterwaul.', 
 'Jellicle', 'Cats', 'have', 'cheerful', 'faces,', 'Jellicle', 'Cats', 
 'have', 'bright', 'black', 'eyes;', 'They', 'like', 'to', 'practise', 
 'their', 'airs', 'and', 'graces', 'And', 'wait', 'for', 'the', 'Jellicle', 
 'Moon', 'to', 'rise.', '']

k=l.count('to')
print k
newList=[(x,l.count(x)) for x in set(l) if x]
print newList

l1=[(x,l.count(x)) for x in set(l) if x[:1].isupper()]
print(l1)

most_frequent=sorted(l1,key=lambda tup:tup[1],reverse=True) # the key returns some value and then the sort function sorts those values.
print(most_frequent)

top_3=most_frequent[:3]
print(top_3)