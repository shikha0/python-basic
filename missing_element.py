#You are given an array of integers that contains elements from 1 to N, with one element missing. Find the missing element

def missing_element(arr, N):
    arr_unique = set(arr)
    print(type(arr))
    for i in range(1, N+1):
        if i not in arr_unique:
            return i
    return None

d = missing_element([1,2,3,5,6], 6)
print(d)