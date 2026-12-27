class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        Was it a car or a cat I saw?
        r
                                  l
        """
        r,l = 0, len(s)-1
        def valid(ch):
            if (ord("A")<=ord(ch) and ord(ch)<=ord("Z")) or (ord("a")<=ord(ch) and ord(ch)<=ord("z")) or (ord("0")<=ord(ch) and ord(ch)<=ord("9")):
                return True
            return False

        while r<l:
            if not valid(s[r]): 
                r+=1
                continue
            if not valid(s[l]): 
                l-=1
                continue
            if s[r].lower() != s[l].lower():
                return False
            r+=1
            l-=1
        return True