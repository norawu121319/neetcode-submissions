# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        results = []

        self.dfs(root, 0, results)

        return results

    def dfs(self, node, depth, results):
        if not node:
            return None

        if depth == len(results):
            results.append(node.val)

        self.dfs(node.right, depth + 1, results)
        self.dfs(node.left, depth + 1, results)