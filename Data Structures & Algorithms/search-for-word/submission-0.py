class Solution(object):
    def exist(self, board, word):
        """
        :type board: List[List[str]]
        :type word: str
        :rtype: bool
        """
        dirs = [[0,1],[1,0],[-1,0],[0,-1]]
        dfsV = set()

        def dfs(idx, r, c):
            if idx == len(word):
                return True

            for dr, dc in dirs:
                nr, nc = r+dr, c+dc
                if (0<=nr<len(board)) and (0<=nc<len(board[0])) and ((nr,nc) not in dfsV):
                    if board[nr][nc] == word[idx]:
                        dfsV.add((nr,nc))
                        if dfs(idx + 1, nr, nc):
                            return True
                        dfsV.remove((nr,nc))
            return False

        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == word[0]:
                    dfsV.add((r,c))
                    if dfs(1, r, c):
                        return True
                    dfsV.remove((r,c))
        return False