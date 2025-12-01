#Given an array of integers, count how many times a specific number appears in the array

def repeation(arr):
    count_dict = {}
    
    for i in arr:
        if i in count_dict:
            count_dict[i] += 1
        else:
            count_dict[i] = 1
    return count_dict


d = repeation([1,2,3,3,3,4,4,5,5,5,5,6,6])
print(d)