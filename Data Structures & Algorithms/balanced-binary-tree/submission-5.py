# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.ans = True
        def helper(node):
            if not self.ans: return False
            if not node: return True

            left = helper(node.left)
            right = helper(node.right)

            if abs(left - right)>1:
                self.ans = False
            
            return max(left,right) + 1
        
        helper(root)
        return self.ans