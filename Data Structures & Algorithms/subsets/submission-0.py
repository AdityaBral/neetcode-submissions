from typing import List

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []

        def backtrack(start: int, path: List[int]):
            result.append(path[:])  # Add a copy of the current subset
            for i in range(start, len(nums)):
                path.append(nums[i])        # Choose
                backtrack(i + 1, path)      # Explore
                path.pop()                  # Un-choose (backtrack)

        backtrack(0, [])
        return result
