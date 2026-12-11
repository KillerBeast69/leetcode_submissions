# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def evaluateTree(self, root: TreeNode | None) -> bool:
        
        def dfs(node):
            if not node.left and not node.right:
                return False if node.val == 0 else True

            left = dfs(node.left)
            right = dfs(node.right)

            return left or right if node.val == 2 else left and right

        return dfs(root)