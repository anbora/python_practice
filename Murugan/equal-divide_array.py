#Find an Index of Array Such that Sum of Left and Right Subarray is Equal

def partitionIndex(arr):
    right_sum, left_sum =0,0

    for i in range(1,len(arr)):
        right_sum = right_sum + arr[i]
    print(right_sum)

    for i in range(0, len(arr)):
        j = i+1
        right_sum = right_sum - arr[j]
        left_sum = left_sum + arr[i]
        if left_sum == right_sum:
            return j


print(partitionIndex([3,2,2,0,2,1,0,4,5]))