# Today's question: Check if two strings are anagrams.

# Inp : s1 = "Silent", s2 = "Listen"
# Out: True

# Inp : s1 = "Hey", s2 = "Hi"
# Out: False

a = input("Enter First String :").lower()
b = input("Enter Second String :").lower()

first = {}
second = {}

for i in a:
    if i in first:
        first[i] += 1
    else:
        first[i] = 1

for i in b:
    if i in second:
        second[i] += 1
    else:
        second[i] = 1

if first == second:
    print(True)
else:
    print(False)