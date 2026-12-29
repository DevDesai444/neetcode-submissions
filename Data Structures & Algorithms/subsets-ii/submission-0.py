class Solution(object):
    def subsetsWithDup(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        self.ans = []

        def helper(cur, idx):
            self.ans.append(list(cur))
            if idx >= len(nums):
                return
            for i in range(idx, len(nums)):
                if i > idx and nums[i] == nums[i - 1]:
                    continue
                cur.append(nums[i])
                helper(cur, i + 1)
                cur.pop()
        helper([],0)
        return self.ans