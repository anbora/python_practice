"""Given an array of integers, 1 ≤ a[i] ≤ n (n = size of array), some elements appear twice and others appear once.
Find all the elements that appear twice in this array.
Could you do it without extra space and in O(n) runtime?
Example:
Input:
[4,3,2,7,8,2,3,1]
Output:
[2,3]"""



from typing import List


def findDuplicates(nums: List[int]):
    rs = []
    for num in nums:
        num = abs(num)
        #print(num)
        if nums[num-1] < 0:
            rs.append(num)
        else:
            nums[num-1] = -nums[num-1]
            print(nums)
    return rs

nums=[4,3,2,7,8,2,3,1]

[4,-3,-2,-7,8,2,-3,-1]

print(findDuplicates(nums))