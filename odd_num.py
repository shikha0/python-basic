def odd_nums(Alist):
    count_dict = {}  # Initialize an empty dictionary to store counts of elements
    
    # Count occurrences of each element in Alist
    for num in Alist:
        if num in count_dict:
            count_dict[num] += 1
            print(count_dict)
        else:
            count_dict[num] = 1
    
    # Find all elements that appear an odd number of times
    odd_elements = []  # List to store elements with odd occurrences
    for num, count in count_dict.items():
        if count % 2 != 0:
            odd_elements.append(num)
    
    return odd_elements

# Example usage
arr = [2, 3, 4, 5, 6, 5, 6, 3, 3, 7, 9, 5]
print(odd_nums(arr))  # Output: [2, 3, 4, 5, 7, 9]
