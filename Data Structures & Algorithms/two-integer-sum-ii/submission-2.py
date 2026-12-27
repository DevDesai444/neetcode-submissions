class Solution:
    def twoSum(self, nums: List[int], tar: int) -> List[int]:
        """
        1,2,3,4
        l
          r
        
        """
        l,r = 0,len(nums)-1

        while l<r:
            cSum = nums[r] + nums[l]
            if cSum<tar:
                l+=1
            elif cSum>tar:
                r-=1
            else:
                return [l+1,r+1]