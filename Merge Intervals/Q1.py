def can_attend_all_appointments(intervals):
    # Step 1: Start time ke mutabiq sort karo
    intervals.sort(key=lambda x: x[0])
    
    # Step 2: Loop chala kar adjacent pairs compare karo
    for i in range(1, len(intervals)):
        pichli_end = intervals[i - 1][1]
        agli_start = intervals[i][0]
        
        # Conflict check
        if pichli_end > agli_start:
            return False  # Overlap mil gaya!
            
    return True  # Koi conflict nahi mila

# Test cases
print(can_attend_all_appointments([[1, 4], [2, 5], [7, 9]]))   # Output: False
print(can_attend_all_appointments([[6, 7], [2, 4], [8, 12]]))  # Output: True