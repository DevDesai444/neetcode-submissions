class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        self.ans = []
        visited = set()

        def helper(curr):
            if len(curr) == len(nums):
                self.ans.append(list(curr))
                return
            for i in range(len(nums)):
                if i not in visited:
                    visited.add(i)
                    curr.append(nums[i])
                    helper(curr)
                    curr.pop()
                    visited.remove(i)
        helper([])
        return self.ans