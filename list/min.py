nums = [3,8,9,7,6]
minimum = nums[0]
for num in nums:
    if num<minimum:
        minimum = nums
print("minimum number:", minimum)