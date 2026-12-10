# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = [0]

        def dfs(maxval, node):
            if not node:
                return
            
            if node.val >= maxval:
                res[0] += 1
            
            maxval = max(maxval, node.val)

            dfs(maxval, node.left)
            dfs(maxval, node.right)

        dfs(root.val, root)

        return res[0]