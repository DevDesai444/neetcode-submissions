# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count=0

        def dfs(node, inPathMax):
            if inPathMax<=node.val:
                self.count += 1
                inPathMax = node.val
            if node.left:
                dfs(node.left, inPathMax)
            if node.right:
                dfs(node.right, inPathMax)
        dfs(root, root.val)
        return self.count