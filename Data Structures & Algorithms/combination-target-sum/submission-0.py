class Solution:
    def combinationSum(self, candidates, target):
        result = []

        def helper(i, current, remaining):
            if remaining == 0:
                result.append(list(current)) # list() makes the copy of current or else result would be just a pointer to current.
                return
            if i == len(candidates) or remaining < 0:
                return
            current.append(candidates[i])
            helper(i, current, remaining - candidates[i])
            current.pop()
            helper(i + 1, current, remaining)

        helper(0, [], target)
        return result