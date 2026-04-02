# return qsort([x for x in arr[1:] if x<arr[0]]) + [arr[0]] + qsort([x for x in arr[1:] if x>=arr[0]])
 
arr=[3,8,1,1,2,9,4]


L1=[x for x in arr[:] if x<arr[len(arr)-1]] #here pivot is last element
L2=[x for x in arr[:] if x>arr[len(arr)-1]]
print(L1)
print(L2)
print(arr)