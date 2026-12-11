# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: TreeNode | None, target: int) -> TreeNode | None:
        
        def dfs(node):
            if not node:
                return True
            
            left = dfs(node.left)
            right = dfs(node.right)

            if left and right and node.val == target:
                return True

            if left:
                node.left = None
            
            if right:
                node.right = None

            return False


        return None if dfs(root) else root