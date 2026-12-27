class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sMap = {} # char -> freq
        for i in s:
            if i not in sMap:
                sMap[i]=1
            else: sMap[i]+=1
        for i in t:
            if i not in sMap:
                return False
            else: 
                sMap[i]-=1
                if sMap[i]==0 : del sMap[i]
        return (len(sMap) == 0)