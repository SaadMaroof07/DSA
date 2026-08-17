# class Solution:
#     def numIslands(self, grid: list[list[str]]) -> int:
#         if not grid:
#             return 0
        
#         rows = len(grid)
#         cols = len(grid[0])
#         island_count = 0
        
#         # Helper DFS function jo pure island ko sink (duba) karega
#         def dfs(r, c):
#             # Base Case: Agar boundary se bahar hain ya cell pehle hi pani '0' hai
#             if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == '0':
#                 return
            
#             # Current land cell ko '0' mark karein takay dobara visit na ho
#             grid[r][c] = '0'
            
#             # 4 directions mai check karein
#             dfs(r + 1, c) # Down
#             dfs(r - 1, c) # Up
#             dfs(r, c + 1) # Right
#             dfs(r, c - 1) # Left

#         # Puri grid ko scan karein
#         for r in range(rows):
#             for c in range(cols):
#                 if grid[r][c] == '1':
#                     # Naya island mila! Count barhayein aur us pure island ko sink karein
#                     island_count += 1
#                     dfs(r, c)
                    
#         return island_count


class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        if not grid:
            return 0
        
        rows = len(grid)
        cols = len(grid[0])
        island_count = 0
        
        # Helper DFS function jo pure island ko sink (duba) karega
        def dfs(r, c):
            # Base Case: Agar boundary se bahar hain ya cell pehle hi pani '0' hai
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == '0':
                return
            
            # Current land cell ko '0' mark karein takay dobara visit na ho
            grid[r][c] = '0'
            
            # 4 directions mai check karein
            dfs(r + 1, c) # Down
            dfs(r - 1, c) # Up
            dfs(r, c + 1) # Right
            dfs(r, c - 1) # Left

        # Puri grid ko scan karein
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    # Naya island mila! Count barhayein aur us pure island ko sink karein
                    island_count += 1
                    dfs(r, c)
                    
        return island_count

# --- TESTING THE CODE ---

# 1. Humne ek 2D Grid array banayi (Isme total 3 islands hain)
test_grid = [
    ["1", "1", "1", "0", "0"],
    ["0", "1", "0", "0", "0"],
    ["0", "0", "1", "1", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "1", "0", "0"]
]

# 2. Solution class ka object banaya
sol = Solution()

# 3. Function ko call kiya aur output print karwayi
result = sol.numIslands(test_grid)

print("--- Execution Result ---")
print(f"Total Number of Islands Found: {result}")
    
