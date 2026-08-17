def sortedSquares(nums):
    n = len(nums)
    result = [0] * n  # Result array same size ki
    
    left = 0
    right = n - 1
    
    # Result array ko piche se bharte huye aana hai
    for pos in range(n - 1, -1, -1):
        left_square = nums[left] * nums[left]
        right_square = nums[right] * nums[right]
        
        if left_square > right_square:
            result[pos] = left_square
            left += 1  # Left pointer aage barhao
        else:
            result[pos] = right_square
            right -= 1 # Right pointer peeche lao
            
    return result

# Run Test Case:
nums = [-4, -1, 0, 3, 10]
print(sortedSquares(nums)) # Output: [0, 1, 9, 16, 100]