# Question 2: Find the first non-repeating character in a string.

s = input("Enter a String:")
unique = {}

for i in s:
    if i in unique:
        unique[i] += 1
    else:
        unique[i] = 1

for i in unique:
  
  if unique[i] == 1:
    print(i)
        

