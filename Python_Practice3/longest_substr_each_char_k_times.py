# Python Program to find the subsequence
# with each character occurring at least
# k times in string s

def findMaxSubKtimes(string, k):
    no_of_chars = 26
    # Taking an extra array to keep
    # record for character count in string
    hash1 = [0]*no_of_chars
    hash2 = [0] * no_of_chars


    # store occurrence ofs characters of pattern
    for i in range(0,len(string)):
        hash1[ord(string[i]) - ord('a')] = hash1[ord(string[i]) - ord('a')] + 1

    start, next_start_index, min_len = 0,0,0

    for j in range(len(string)):
        if hash1[ord(string[i]) - ord('a')] < k:
            next_start_index = next_start_index + j
            start = start + j



