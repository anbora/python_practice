#Smallest subarray with sum greater than a given value

def smallestSubWithSum(arr,k):
    n = len(arr)

    start = 0
    end = 0
    min_len = n + 1
    cur_sum = 0
    x = 0

    while end < n:
        while (cur_sum < k and end < n):
            cur_sum = cur_sum + arr[end]
            print(cur_sum)
            end = end + 1
        while cur_sum >= k and start < n and x < min_len:
            min_len = min(min_len, (end - start))
            print("min len is ",min_len)
            cur_sum = cur_sum - arr[start]
            print("curr sum is ",cur_sum)
            start = start + 1
            x = end - start
        print("loop")

   # print(cur_sum)
    print(min_len)

#smallestSubWithSum([3,-1,3,5,2,-2,4,2,4], 7)
smallestSubWithSum([3, 1, 7, 1, 2],11)