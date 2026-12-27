class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        Prod = [1]*len(nums)
        
        for i in range(1,len(nums)):
            Prod[i] = Prod[i-1]*nums[i-1]

        temp = 1
        for i in range(len(nums)-2,-1,-1):
            temp*=nums[i+1]
            Prod[i] *= temp
        return Prod