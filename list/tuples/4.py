nums = [3,4,5,6,7,8,4]
sum = 0
for i in nums:
    if i % 2 == 0:
        sum = sum + i
print("sum of even numbers:", sum)