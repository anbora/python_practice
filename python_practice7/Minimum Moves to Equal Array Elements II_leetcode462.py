#https://www.youtube.com/watch?v=uNC7Gwrc78I

"""Given an integer array nums of size n, return the minimum number of moves required to make all array elements equal.

In one move, you can increment or decrement an element of the array by 1.

Test cases are designed so that the answer will fit in a 32-bit integer.



Example 1:

Input: nums = [1,2,3]
Output: 2
Explanation:
Only two moves are needed (remember each move increments or decrements one element):
[1,2,3]  =>  [2,2,3]  =>  [2,2,2]"""


def minMoves(L):
    m=sorted(L)[len(L)//2] #this is median
    return sum(abs(x-m) for x in L)