def findUnsortedSubarray(nums):
    n = len(nums)
    left_end = -1
    right_end = -1
    
    max_val = float('-inf')
    min_val = float('inf')
    
    # 1. Left se Right: Rightmost unsorted element dhoondo
    for i in range(n):
        max_val = max(max_val, nums[i])
        if nums[i] < max_val:
            right_end = i
            
    # 2. Right se Left: Leftmost unsorted element dhoondo
    for i in range(n - 1, -1, -1):
        min_val = min(min_val, nums[i])
        if nums[i] > min_val:
            left_end = i
            
    # Agar poori array pehle se sorted ho
    if right_end == -1:
        return 0
        
    return right_end - left_end + 1

# Test
nums = [2, 6, 4, 8, 10, 9, 15]
print(findUnsortedSubarray(nums))  # Output: 5