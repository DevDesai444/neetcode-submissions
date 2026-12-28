# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isSame(node, sNode):
            if (not node) and (not sNode): return True
            elif (not node) or (not sNode): return False
            else:
                if (node.val != sNode.val): return False
                else:
                    return isSame(node.left, sNode.left) and isSame(node.right, sNode.right)
        def dfs(node):
            if not node: return False
            if isSame(node, subRoot): return True
            return dfs(node.left) or dfs(node.right)

        return dfs(root)