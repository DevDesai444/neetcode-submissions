# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def helper(node,low,high):
            if not node: 
                return True
            if node.val <= low or node.val >= high: return False
            if not helper(node.left, low, node.val): return False
            if not helper(node.right, node.val, high): return False
            return True
            # if node.left:
            #     if node.left.val >= node.val:
            #         return False
            #     else:
            #         if not helper(node.left, low, node.val): return False
            # if node.right:
            #     if node.right.val <= node.val:
            #         return False
            #     else:
            #         if not helper(node.right, node.val, high): return False
            # return True
        return helper(root, float('-inf'), float('inf'))