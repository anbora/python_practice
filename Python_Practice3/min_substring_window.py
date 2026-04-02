"""Given two strings string1 and string2, the task is to find the smallest substring in string1 containing all characters of
string2 efficiently."""

def findMinSubString(string, pat):
    no_of_chars = 256
    hash_pat = [0]*no_of_chars
    hash_str = [0]*no_of_chars

    # store occurrence ofs characters of pattern
    for i in range(0,len(pat)):
        hash_pat[ord(pat[i])] = hash_pat[ord(pat[i])] + 1

    start, next_start_index, min_len = 0,-1,float('inf')

    # start traversing the string
    count = 0 # count of characters
    for j in range(0, len(string)):
        # count occurrence of characters of string
        hash_str[ord(string[j])] = hash_str[ord(string[j])] + 1
# now if char in string exist in pattern (hash_pat[ord(string[j])]!=0) and also if the count of occurence of the this char in
# string is till now less than or at max equal to it's occurrence in pattern (hash_str[ord(string[j])] <= hash_pat[ord(string[j])])
# then we can count it valid acquire!.e increase the count
        if(hash_pat[ord(string[j])]!=0 and hash_str[ord(string[j])] <= hash_pat[ord(string[j])]):
            count = count + 1
            if count == len(pat):
                while(hash_str[ord(string[start])] > hash_pat[ord(string[start])] or hash_pat[ord(string[start])]==0):
                    #remove it
                    hash_str[ord(string[start])] = hash_str[ord(string[start])] - 1
                    start = start + 1
                len_window = j - start + 1
                if len_window < min_len:
                    min_len = len_window
                    next_start_index = start
    if next_start_index == -1:
        print("No such window exist")
        return ""
    return string[next_start_index : next_start_index + min_len]



