# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # return true if it's height-balanced
        # left and righ tsubtrees of every node differ in height by no more than 1 
        # need to use abs(difference)
        # base case would be if there is no nodes which would be true balanced

        # perform DFS where we capture the height and if the left and subtree is balanced too

        def dfs(node): # return [height,isBalanced]
            if not node:
                return [0,True]
            
            leftTree = dfs(node.left)
            rightTree = dfs(node.right)

            # is balanced if the left tree and right tree are balanced and if there heights are no more than 1
            isBalanced = leftTree[1] and rightTree[1] and abs(leftTree[0] - rightTree[0]) < 2

            return [1+max(leftTree[0],rightTree[0]), isBalanced]

        return dfs(root)[1]
