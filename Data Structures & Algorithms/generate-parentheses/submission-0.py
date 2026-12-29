class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        """
        :type n: int
        :rtype: List[str]
        """
        self.ans = []

        def helper(curr,o,c):
            if len(curr)>=2*n:
                self.ans.append(str(curr))
                return
            if o < n:
                helper(curr+"(", o+1,c)
            if c < o:
                helper(curr+")",o,c+1)
        helper("",0,0)
        return self.ans