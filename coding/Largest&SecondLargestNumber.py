numbers = [10, 25, 8, 40, 15, 30]
largest = 0
sec_largest = 0

for n in numbers:
    if n > largest:   #10>0/ 25>10 / 40>25/15>40
        sec_largest = largest    #0 / 10 / 25
        largest = n        #10 / 25 / 40
    elif n > sec_largest:  #8>0/15>25 
        sec_largest = n      # 8

print(largest)
print(sec_largest)



