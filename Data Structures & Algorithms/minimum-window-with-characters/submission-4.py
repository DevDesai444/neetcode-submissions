class Solution:
    def minWindow(self, s, t):
        l, r, minL, minS = 0, 0, 100001, ""

        tarH = {}
        for ch in t:
            if ch not in tarH:
                tarH[ch] = 1
            else:
                tarH[ch] += 1

        winH = {}
        have = 0
        need = len(tarH)

        while r < len(s):
            if s[r] not in winH:
                winH[s[r]] = 1
            else:
                winH[s[r]] += 1

            if s[r] in tarH and winH[s[r]] == tarH[s[r]]:
                have += 1

            while have == need:
                if (r - l + 1) <= minL:
                    minL = (r - l + 1)
                    minS = s[l:r + 1]

                if s[l] in tarH and winH[s[l]] == tarH[s[l]]:
                    have -= 1
                winH[s[l]] -= 1
                if winH[s[l]] == 0:
                    del winH[s[l]]
                l += 1
            r += 1
        return minS