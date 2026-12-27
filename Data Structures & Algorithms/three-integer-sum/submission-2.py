class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = set()
        for i in range(len(nums)):
            l,r = i+1, len(nums)-1

            while l<r:
                cSum = nums[i] + nums[l] + nums[r]
                if cSum>0:
                    r-=1
                elif cSum<0:
                    l+=1
                else: # ==
                    ans.add((nums[i], nums[l], nums[r]))
                    l+=1
                    r-=1
        res = []
        for a in ans:
            res.append(list(a))
        return res