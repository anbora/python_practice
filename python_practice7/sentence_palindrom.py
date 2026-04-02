#Given a string, determine if it is a palindrome, considering only alphanumeric characters and ignoring cases.

# Note: For the purpose of this problem, we define empty string as valid palindrome.
# Example 1:
# Input: "A man, a plan, a canal: Panama"
# Output: true
# Example 2:
# Input: "race a car"
# Output: false

def sentencePalindrome(s):
    l=0
    h=len(s) -1
    s=s.lower()

    while(l<=h):
        if(not(s[l]>='a' and s[l]<='z')):
            l=l+1
        elif (not(s[h]>='a' and s[h] <='z')):
            h=h-1
        elif s[l] == s[h]:
            l=l+1
            h=h-1
        else:
            return False
    return True

print(sentencePalindrome("A man, a plan, a canal: Panama"))