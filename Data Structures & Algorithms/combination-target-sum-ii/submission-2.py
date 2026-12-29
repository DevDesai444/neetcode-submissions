class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result = []

        def helper(idx, cur, rem):
            if rem == 0:
                result.append(list(cur))
                return
            if rem < 0:
                return

            for i in range(idx, len(candidates)):
                if i > idx and candidates[i] == candidates[i - 1]:
                    continue
                cur.append(candidates[i])
                helper(i + 1, cur, rem - candidates[i])
                cur.pop()

        helper(0, [], target)
        return result