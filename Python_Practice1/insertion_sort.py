def insertion(arr):
    for i in range(1,len(arr)):
        temp=arr[i]
        k=i-1

        while k>=0 and arr[k]>temp:
            arr[k+1]=arr[k]
            k=k-1

        arr[k+1]=temp

alist = [54,26,93,17,77,31,44,55,20]

insertion(alist)

print(alist)





