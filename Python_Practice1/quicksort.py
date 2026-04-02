# return qsort([x for x in arr[1:] if x<arr[0]]) + [arr[0]] + qsort([x for x in arr[1:] if x>=arr[0]])
 
arr=[3,8,1,2,9,4,1,0,15,7]

def quicksort(arr):
    if len(arr) <= 1:
          return arr
    return quicksort([x for x in arr if x<arr[len(arr)-1]]) + [arr[len(arr)-1]] + quicksort([x for x in arr if x>arr[len(arr)-1]])


L1=[x for x in arr[:] if x<arr[len(arr)-1]]
L2=[x for x in arr[:] if x>arr[len(arr)-1]]
L3=[x for x in arr if x<arr[len(arr)-1]]
print(L3)
print(L2)
print(quicksort(arr))