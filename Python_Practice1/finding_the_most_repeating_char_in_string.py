import collections

a='szvdhgvshzvvsbdhghgfjgfjdhsgywgrgfrgfgrhe'

d = collections.defaultdict(int) #gtes you a dictionary with values as int
for c in a:
    #print(d[c])
    d[c] += 1
print(d.items())
print(sorted(d.items(), key=lambda x: x[1], reverse=True)[0])

