tup=[('a', 0), ('b', 1), ('c', 2), ('d', 3), ('e', [4]), ('f', 5), ('g', 6)]

h={}

[h.update({k:v}) for k,v in tup]
print(h)

#now add a tuple to it as a new value

if 'new_key' not in h:
    h['new_key'] = ('h',7)

print(h)


if 'e' not in h:
    h['e']=[5]
else:
    h['e'].append((0,0))

print(h)

