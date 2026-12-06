nums = [7, 6, 4, 3, 9]

print(nums[0])

length = len(nums)
print(nums[length - 1])

for i in range(len(nums)): # go thorough each index of our list
    print(nums[i]) # print each item of our list

total = 0
for i in range(len(nums)):
    item = nums[i] # get the number at this index
    total = total + item

print("The sum is:", total)