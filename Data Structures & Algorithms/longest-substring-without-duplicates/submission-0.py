class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        abcabcbb
         l
           r
        last = {a:3, b:1, c:2}
        maxl = 3
        """
        last = {} # char -> idx
        l, r, maxl = 0,0,0

        while r<len(s):
            if s[r] in last:
                l = max(l, last[s[r]]+1)
            last[s[r]] = r
            maxl = max(maxl, r-l+1)
            r+=1
        return maxl