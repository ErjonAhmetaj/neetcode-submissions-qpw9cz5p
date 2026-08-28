class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        num = sorted(nums)
        return num[-2] * num[-1] - num[0] * num[1]