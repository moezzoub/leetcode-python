from typing import List

class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        sort = sorted(nums)
        maximun = 0
        left = 0
        right = len(nums) -1

        while left < right:
            maximun = max(sort[left] + sort[right], maximun)
            left += 1
            right -= 1
        return maximun
