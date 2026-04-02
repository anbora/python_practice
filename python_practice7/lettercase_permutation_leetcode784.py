"""Given a string s, we can transform every letter individually to be lowercase or uppercase to create another string.

Return a list of all possible strings we could create. You can return the output in any order.



Example 1:

Input: s = "a1b2"
Output: ["a1b2","a1B2","A1b2","A1B2"]"""

def letterCasePermutation(S):
    res = ['']
    for ch in S:
        tmp = []
        for i in res:
            if ch.isalpha():
                tmp.append(i + ch.upper())
                print("tmp is {}".format(tmp))
                tmp.append(i + ch.lower())
                print("tmp is {}".format(tmp))
            else:
                tmp.append(i + ch)
                print("tmp is {}".format(tmp))
        res = tmp
        print("res is {}".format(res))
    return res

print(letterCasePermutation("a1B2"))