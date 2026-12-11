# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: TreeNode | None) -> int:
        
        def dfs(node):
            if not node:
                return 0, 0

            withleft, withoutleft = dfs(node.left)
            withright, withoutright = dfs(node.right)

            withroot = node.val + withoutleft + withoutright
            withoutroot = withleft + withright

            return max(withroot, withoutroot), withoutroot
        
        w, wo = dfs(root)

        return max(w, wo)