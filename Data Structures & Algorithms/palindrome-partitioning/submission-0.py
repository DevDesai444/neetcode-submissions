class Solution(object):
    def partition(self, s):
        """
        :type s: str
        :rtype: List[List[str]]
        """
        result = []
        def isPalin(st):
            left = 0
            right = len(st) - 1
            while left < right:
                if st[left] != st[right]:
                    return False
                left += 1
                right -= 1
            return True

        def helper(i, curr):
            if i == len(s):
                result.append(list(curr))
                return
            for end in range(i+1, len(s)+1):
                sub = s[i:end]
                if isPalin(sub):
                    curr.append(sub)
                    helper(end, curr)
                    curr.pop()
        helper(0, [])
        return result