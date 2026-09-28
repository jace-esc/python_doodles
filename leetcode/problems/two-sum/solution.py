def two_sum(nums: list[int], target: int) -> list[int]:

    complement = 0
    seen = {}

    for i, num in enumerate(nums):
        complement = target - nums[i]
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i    
        
    return []
