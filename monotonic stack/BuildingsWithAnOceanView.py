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