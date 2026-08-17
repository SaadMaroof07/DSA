class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        # 1. Starting pixel ka purana color save karein
        starting_color = image[sr][sc]
        
        # 2. Agar naya color pehle se hi wahi hai jo purana tha, toh kuch karne ki zaroorat nahi
        if starting_color == color:
            return image
            
        rows = len(image)
        cols = len(image[0])
        
        # 3. Recursive helper function (DFS)
        def dfs(r, c):
            # Base Case: Agar boundary se bahar hain ya cell ka color starting_color se match nahi karta
            if r < 0 or r >= rows or c < 0 or c >= cols or image[r][c] != starting_color:
                return
            
            # Color ko naye color se replace karein
            image[r][c] = color
            
            # 4 directions mai flood fill failayein
            dfs(r + 1, c) # Down
            dfs(r - 1, c) # Up
            dfs(r, c + 1) # Right
            dfs(r, c - 1) # Left
            
        # 4. Starting point se DFS shuru karein
        dfs(sr, sc)
        
        return image

# --- TESTING THE CODE ---

# 1. Input Image Array
test_image = [
    [1, 0, 1],
    [1, 1, 0],
    [1, 0, 1]
]

# Parameters: row=1, col=1 par click kiya, aur new color = 2
sr, sc, new_color = 1, 1, 2

# 2. Solution run karna
sol = Solution()
output_image = sol.floodFill(test_image, sr, sc, new_color)

# 3. Output print karna
print("--- Resulting Image Array ---")
for row in output_image:
    print(row)