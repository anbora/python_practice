#You are given an unordered array consisting of consecutive integers  [1, 2, 3, ..., n] without any duplicates. You are allowed to swap any two elements.
# You need to find the minimum number of swaps required to sort the array in ascending order.

def minSwapsSort(arr):
    a = dict(enumerate(arr, 1))
    b = {v: k for k, v in a.items()}
    count = 0
    for i in a:
        x = a[i]
        if x != i:
            y = b[i]
            a[y] = x
            b[x] = y
            count += 1
    return count


#n = int(input())
arr = list(map(int, input().split()))
print(arr)
print(minSwapsSort(arr))
