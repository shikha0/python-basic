#Write a Python function that accepts a string and counts upper and lower case letters

def uperlower(name):
   upper = 0
   lower = 0
   for i in name:
      if i.isupper():
         upper += 1
      else:
         lower += 1
   return (upper, lower)

uplow = uperlower("helloWORLDZ")
print(uplow)

   