numbers = [1, 2, 3, 5, 6]
expected_sum = 0
actual_sum = sum(numbers)
for i in range(1,7):
    expected_sum += i
m = expected_sum - actual_sum
print(m)
