# Question 1: Check if a string is Palindrome.

s = input("Enter a string :")
reversed_string = ""

for i in s:
    reversed_string = i + reversed_string
    
if s == reversed_string:

    print("It is pallindrome")
        
else:
    print("Not a Pallinrome")
        

