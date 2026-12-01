# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # Recursive Solution
    '''
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        def invert(root):
            if not root:
                return 
            
            invert(root.left)
            invert(root.right)
            
            root.left, root.right = root.right, root.left

        invert(root)
        return root
    '''
    # BFS Solution
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root: 
            return None
        q = deque([root])
        
        while(q):
            node = q.popleft()
            node.right, node.left = node.left, node.right

            if node.right:
                q.append(node.right)
            if node.left:
                q.append(node.left)
        
        return root














