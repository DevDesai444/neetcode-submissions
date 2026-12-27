class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows, cols, sqs = {},{},{}

        for r in range(len(board)):
            for c in range(len(board)):
                if board[r][c]==".":
                    continue
                if r not in rows:
                    rows[r]=set()
                else:
                    if board[r][c] in rows[r]:
                        return False
                rows[r].add(board[r][c])

                if c not in cols:
                    cols[c]=set()
                else:
                    if board[r][c] in cols[c]:
                        return False
                cols[c].add(board[r][c])

                if (r//3,c//3) not in sqs:
                    sqs[(r//3),c//3]=set()
                else:
                    if board[r][c] in sqs[(r//3),c//3]:
                        return False
                sqs[(r//3),c//3].add(board[r][c])
                    
        return True