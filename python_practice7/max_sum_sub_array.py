"""Given an integer array nums, find the contiguous subarray (containing at least one number) which has the largest sum and return its sum.



Example 1:

Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: [4,-1,2,1] has the largest sum = 6."""

#https://leetcode.com/problems/maximum-subarray/discuss/20194/A-Python-solution
#explanation: https://www.youtube.com/watch?v=2MmGzdiKR9Y




def max_sum_subarray(arr):

    maxSum=arr[0]
    currSum=arr[0]

    for num in arr[1:]:
        x=num+currSum
        print("num: {} --> curr_sum: {}".format(num,x))
        currSum = max(num,num+currSum)
        print("old_maxsum: {} -> currsum: {}".format(maxSum, currSum))
        maxSum = max(maxSum,currSum)
        print("new_maxsum: {} -> currsum: {}".format(maxSum, currSum))
    return maxSum


a=[1,4,7,-5,6]

print(max_sum_subarray(a))