# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # node x is good if the path from the root of the tree to the node x contains
        # no nodes with a value greater than the value of node x 
        # return number of good nodes within the tree

        # we want to find the number of good nodes from the left and right subtree

        def dfs(node, val):
            if not node: 
                return 0
            
            isGood = 0
            nextVal = max(val,node.val)

            if node.val == nextVal:
                isGood = 1

            leftTree = dfs(node.left, nextVal)
            rightTree = dfs(node.right,nextVal)

            return isGood + leftTree + rightTree
        
        return dfs(root, root.val)