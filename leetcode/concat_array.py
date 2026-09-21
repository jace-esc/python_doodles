
nums = [1,2,1]

print(nums)
print(len(nums))
print('\n')
i = 0

nums_alt = []

# Gets all numbers in array num
for i in range(len(nums)):
    print(nums[i])
    nums_alt.append(nums[i])

print(nums_alt)

# Appends all elements of num_alt to new array
for i in range(len(nums_alt)):
    print(nums_alt[i])
    nums.append(nums_alt[i])

print(nums)

# Run-Time O(n)