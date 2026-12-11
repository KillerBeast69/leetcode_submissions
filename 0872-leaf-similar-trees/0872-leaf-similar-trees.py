# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        seq1 = []
        def dfs1(node):
            if not node:
                return

            dfs1(node.left)
            dfs1(node.right)

            if not node.left and not node.right:
                seq1.append(node.val)

            return

        seq2 = []
        def dfs2(node):
            if not node:
                return

            dfs2(node.left)
            dfs2(node.right)

            if not node.left and not node.right:
                seq2.append(node.val)

        dfs1(root1)
        dfs2(root2)

        return True if seq1 == seq2 else False
        

        