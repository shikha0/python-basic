#anagram
def find_anagrams(s, p):
    result = []
    len_p = len(p)
    len_s = len(s)
    
    # Early exit if p is longer than s
    if len_p > len_s:
        return result
    
    # Sort the target string p
    sorted_p = sorted(p)
    print(sorted_p)
    
    # Slide window through s and compare sorted substrings
    for i in range(len_s - len_p + 1):
        current = s[i:i+len_p]
        if sorted(current) == sorted_p:
            result.append(i)
    
    return result

s = find_anagrams('cabbsde','acb')
print(s)