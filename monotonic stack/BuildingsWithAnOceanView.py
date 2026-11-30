'''
1762. Buildings with an ocean view

Time complexity: O(n)
Space complexity: O(n)
'''

class Solution:
    def findBuildings(self, heights: list[int]) -> list[int]:
        n = len(heights)
        right_max = heights[-1]
        buildings = [n - 1]
        
        for i in range(n - 2, -1, -1):
            if heights[i] > right_max:
                buildings.append(i)
                right_max = heights[i]
        
        return buildings[::-1]
        
    def findBuildingsWithStack(self, heights: list[int]) -> list[int]:
        n = len(heights)
        buildings = []
        
        for i, h in enumerate(heights):
            while buildings and heights[buildings[-1]] <= h:
                buildings.pop()
            
            buildings.append(i)
            
        
        return buildings
        
'''
Testcases:
[4,2,3,1] -> [0,2,3]
[2,2,2,2] -> [3]
[4,3,2,1] -> [0,1,2,3]
[3] -> [0]
'''