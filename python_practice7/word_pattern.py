"""Given a pattern and a string s, find if s follows the same pattern.

Here follow means a full match, such that there is a bijection between a letter in pattern and a non-empty word in s.



Example 1:

Input: pattern = "abba", s = "dog cat cat dog"
Output: true
Example 2:

Input: pattern = "abba", s = "dog cat cat fish"
Output: false"""


def wordPattern(pattern, str):
    s = pattern
    t = str.split()
    print(t)
    print(list(zip(s,t)))
    print(set(zip(s,t)))
    return len(set(zip(s, t))) == len(set(s)) == len(set(t)) and len(s) == len(t)

print(wordPattern("abba","dog cat cat dog"))