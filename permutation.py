def is_permutation(arr):
    N = len(arr)
    arr.sort()
    
    # Check if sorted array contains numbers from 1 to N
    for i in range(N):
        if arr[i] != i + 1:
            return False
    return True

# Example usage:
arr = [4, 1, 3, 2]
print(is_permutation(arr))  # Output: True

arr = [1, 2, 2, 4]
print(is_permutation(arr))  # Output: False
