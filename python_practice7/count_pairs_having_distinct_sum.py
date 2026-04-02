"""Given an array arr[] of size N and an integer K, the task is to find the count of distinct pairs in the array whose sum is equal to K.

Examples:

Input: arr[] = { 5, 6, 5, 7, 7, 8 }, K = 13
Output: 2
Explanation:
Pairs with sum K( = 13) are { (arr[0], arr[5]), (arr[1], arr[3]), (arr[1], arr[4]) }, i.e. {(5, 8), (6, 7), (6, 7)}.
Therefore, distinct pairs with sum K( = 13) are { (arr[0], arr[5]), (arr[1], arr[3]) }.
Therefore, the required output is 2. """

def countDistinctPairs(arr,n,k):
    pairs=0
    arr=sorted(arr)
    i=0
    j=n-1

    while(i<j):
        if(arr[i] + arr[j] ==k):
            while(i < j and arr[i]==arr[i+1]):
                i=i+1
            while(j>i and arr[j]==arr[j-1]):
                j=j-1

            pairs=pairs+1
            i=i+1
            j=j-1

        elif (arr[i] + arr[j] <k):
            i=i+1
        else:
            j=j-1
    return pairs


arr = [5, 6, 5, 7, 7, 8]
N = len(arr)
K = 13

print(countDistinctPairs(arr, N, K))
