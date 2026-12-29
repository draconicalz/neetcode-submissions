# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        
        find = {}

        def dfs(node):
            good = False
            if node.val in find: good = True

            find[k - node.val] = node.val
            if node.right: 
                if dfs(node.right): good = True
            if node.left: 
                if dfs(node.left): good = True
            return good

        return dfs(root)

