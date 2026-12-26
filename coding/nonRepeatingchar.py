string = "aabbcde"
freq = {}
for ch in string:
    freq[ch] = freq.get(ch,0) + 1

print(freq)