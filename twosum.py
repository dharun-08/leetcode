from typing import List

class Solution:
    #brute force solution is to use two loops
    def twoSum(self,arr,target) -> List[int]:
        seen = {}
        for i, num in enumerate(arr):
            complement = target - num
            if complement in seen:
                return [seen[complement],i]
            seen[num] = i
        return None

solution1 = Solution()
arr = [3,2,3]
target = 6
print(solution1.twoSum(arr,target))