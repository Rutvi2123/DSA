# Input: "listen"
#        "silent"
# Output: Anagram

# Input: "hello"
#        "world"
# Output: Not anagram

s1 = input("Enter a string1: ")
s2 = input("Enter a string1: ")

if len(s1)!= len(s2):
    print("Not a Anagram")
else:
    for i in s1:
        if i in s2:
            s2 = s2.replace(i,"",1)
        else:
            print("Not an anagram")
            break
    else:
        print("Anagram")