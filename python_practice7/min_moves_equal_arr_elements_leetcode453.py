#https://leetcode.com/problems/minimum-moves-to-equal-array-elements/discuss/491124/Python-using-decreasing-with-step-by-step-description-(Not-a-one-liner)

def minMoves(nums):
        moves: int = 0
        min_value: int = min(nums)

        for element in nums:
            difference = element - min_value
            moves += difference

        return moves

l=[1,2,3]

print(minMoves(l))