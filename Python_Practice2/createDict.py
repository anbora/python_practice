keys = 'abcd'
values = range(1,5)

d = {k:v for k,v in zip(keys,values) if v%2 == 0}
print(d)

counter = dict.fromkeys(['a','b','c'],2)
print(counter)

counter2 = dict.fromkeys('abc',3)
print(counter2)