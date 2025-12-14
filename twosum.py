from typing import List

class Solution:
    def twoSum(self,arr,target) -> List[int]:
        ans = []
        #brute force solution is to use two loops
        for i in range(0,len(arr)-1):
            for j in range(i+1,len(arr)):
                s = arr[i] + arr[j]
                if s == target:
                    ans.append(i)
                    ans.append(j)
                    return ans
        return None

solution1 = Solution()
arr = [3,2,3]
target = 6
print(solution1.twoSum(arr,target))