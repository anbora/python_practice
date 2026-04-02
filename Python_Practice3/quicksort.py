def partition(arr, low, high):
    i = low - 1
    pivot = arr[high]
    for j in range(low, high):
        if arr[j] <= pivot:
            i = i + 1
            arr[i], arr[j] = arr[j], arr[i]

    temp = arr[i + 1]
    arr[i + 1] = pivot
    arr[high] = temp
    #print(i+1-low,end = " ")
    return i + 1


def quickSort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quickSort(arr, low, pi - 1)
        quickSort(arr, pi + 1, high)


arr = [15, 11, 7, 18, 21, 12, 14]
n = len(arr)
quickSort(arr, 0, n - 1)
print(arr)
