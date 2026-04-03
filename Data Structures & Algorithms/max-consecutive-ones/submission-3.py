class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxconsec = 0
        count = 0
        for num in nums:
            if num == 1:
                count += 1
            else:
                if count > maxconsec:
                    maxconsec = count
                count = 0
        if count > maxconsec:
            maxconsec = count
        return maxconsec