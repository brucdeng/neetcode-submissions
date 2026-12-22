# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        queue = deque([root])
        while queue:
            levelSize = len(queue)
            rightMost = None
            for i in range(levelSize):
                node = queue.popleft()
                if node:
                    rightMost = node
                    queue.append(rightMost.left)
                    queue.append(rightMost.right)
            if rightMost:
                res.append(rightMost.val)
                # queue: null, 4, null, 5
        return res