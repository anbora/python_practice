from typing import List


def maxSumSubarray(nums: List[int]) -> int:
    partialSum, minSum = 0, 0
    result = nums[0]

    for val in nums:
        partialSum = val + partialSum

        result = max(result,partialSum - minSum)
        minSum = min(minSum, partialSum)
    return result

print(maxSumSubarray([1,-1,1,2,0,3,-4]))