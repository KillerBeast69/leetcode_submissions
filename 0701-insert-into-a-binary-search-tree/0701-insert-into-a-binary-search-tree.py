# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        cur = root
        parent = cur

        if not root:
            return TreeNode(val)
                        
        while cur:
            parent = cur

            if val > cur.val:
                cur = cur.right
            elif val < cur.val:
                cur = cur.left

        if val < parent.val:
            parent.left = TreeNode(val)

        if val > parent.val:
            parent.right = TreeNode(val)

        return root