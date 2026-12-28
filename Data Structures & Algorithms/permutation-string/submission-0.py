class Solution:
    def checkInclusion(self, tar, s):
        """
        eidbaooo
        l 
         r
        tarH = {a:1,b:1}
        winH = {e:1,i:1}
        """
        ts = len(tar)
        if len(s) < ts:
            return False

        tarH = {}
        for ch in tar:
            if ch in tarH:
                tarH[ch] += 1
            else:
                tarH[ch] = 1

        winH = {}
        for ch in s[0:ts]:
            if ch in winH:
                winH[ch] += 1
            else:
                winH[ch] = 1

        if winH == tarH:
            return True

        l = 0
        r = ts
        while r < len(s):
            if s[r] in winH:
                winH[s[r]] += 1
            else:
                winH[s[r]] = 1

            winH[s[l]] -= 1
            if winH[s[l]] == 0:
                del winH[s[l]]

            l += 1
            r += 1
            if winH == tarH:
                return True
        return False