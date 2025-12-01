# input aabbbccaaa
# expected output a2b3c2a3

def compress_string(inputting):
  appending_list = []
  count = 1
  for i in range (1, len(inputting)):
      print(i)
      if inputting[i] == inputting [i-1]:
        count += 1
      else:
        appending_list.append(inputting[i-1] + str(count))
        count = 1
  print(count)
  appending_list.append(inputting[-1] + str(count))

  return ''.join(appending_list)

input_str = "aabbbccaaa"
output_str = compress_string(input_str)
print(output_str)
    