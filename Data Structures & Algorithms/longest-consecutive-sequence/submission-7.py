class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        hMap = set(nums)
        maxc = 0

        for n in hMap:
            if n-1 not in hMap:
                count=1
                while (n+count) in hMap:
                    count+=1
                maxc = max(count, maxc)
        return maxc