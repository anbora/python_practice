#https://www.youtube.com/watch?v=9Ifuv46fmo4

# find minimum increment to make elements of an array all unique

from typing import List

# as we have used sort , so time complexity nlogn and space complxty is o(1) for using pre to store A[0]
class Solution:
    def minIncrementForUnique(self,A: List[int]) -> int:
        if not A:
            return 0
        A.sort()

        prev = A[0]
        n = len(A)
        ans = 0

        for i in range(1,n):
            cur = A[i]
            if cur <= prev:
                ans = ans + (prev - cur + 1)
                cur = prev + 1
            prev = cur
        return ans

a = Solution()

res=a.minIncrementForUnique([2,3,1,2,2])
print(res)
