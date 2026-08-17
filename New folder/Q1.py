def findDisappearedNumbers(nums):
    i = 0
    # Step 1: Cyclic Sort
    while i < len(nums):
        correct_index = nums[i] - 1
        
        # Sahi position par bhejo agar wahan pehle se wohi number na ho
        if nums[i] != nums[correct_index]:
            nums[i], nums[correct_index] = nums[correct_index], nums[i]
        else:
            i += 1

    # Step 2: Missing numbers collect karo
    missing_numbers = []
    for index in range(len(nums)):
        # Agar index par jo number hona chahiye wo nahi hai
        if nums[index] != index + 1:
            missing_numbers.append(index + 1)

    return missing_numbers

# Test Case
nums = [4, 3, 2, 7, 100, 2, 3, 1] 
# nums =[1,2,2,3,3,4,7,8]
print(findDisappearedNumbers(nums))  # Output: [5, 6]