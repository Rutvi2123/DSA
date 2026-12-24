n = int(input("Enter a number: "))
original = n
p = 0
while n>0:
    digit = n%10 
    p = p*10 + digit 
    n = n//10

if original == p:
    print("Palindrome")
else:
    print("Not a Palindrome")
