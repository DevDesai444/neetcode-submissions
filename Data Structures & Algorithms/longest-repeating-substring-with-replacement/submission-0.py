class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l,r,maxl = 0,0,0
        hMap = {} # char -> freq inside window

        while r<len(s):
            if s[r] in hMap: hMap[s[r]] +=1
            else: hMap[s[r]] =1

            while ((r-l+1) - max(hMap.values()))>k:
                hMap[s[l]] -=1
                l+=1
            maxl = max(maxl,(r-l+1))
            r+=1
        return maxl