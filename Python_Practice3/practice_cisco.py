arr='[0,100,5,90,1,78,65,2,45,30]'

print(type(arr))

res = [int(i) for i in arr.strip('][').split(',')]
print(res)
print(type(res))

import json

new = json.loads(arr)
print(new)
print(type(new))

import ast

list1 = ast.literal_eval(arr)
print(list1)
print(type(list1))