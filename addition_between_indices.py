# Given an array of integers, find the sum of all elements between two indices A and B.

def in_between_number_addition(arr,A,B):
    sliced = []
    for i in arr:
        sliced = arr[A:B+1]
    return sum(sliced)

d = in_between_number_addition([1,2,3,4,5,6],3,5)
print(d)