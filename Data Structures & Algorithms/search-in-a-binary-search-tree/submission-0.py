# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        def search(node, val):
            if node.val == val: return node
            if node.val > val:
                if not node.left: return None
                return search(node.left, val)
            if node.val < val:
                if not node.right: return None
                return search(node.right, val)
            
        return search(root, val)
