# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # return level order traversal of it's value from left to right as a nested list
        # perform BFS
        # utilize a queue to keep track of the values within each level pop the current node and add it's children if it has children

        res = []
        queue = deque([root]) if root else deque()

        while queue:
            currList = []
            for _ in range(len(queue)):
                node = queue.popleft()
                currList.append(node.val)
                if(node.left):
                    queue.append(node.left)
                if(node.right):
                    queue.append(node.right)
            res.append(currList)
        
        return res
