#find largest no. in a list

lst = [1,8,89,99,67,11,78]
pt = lst[0]
for i in lst:
   if i > pt:
      pt = i
print(pt)