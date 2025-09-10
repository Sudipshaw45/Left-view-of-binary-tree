class Node:
    def __init__(self, val): 
        self.data = val
        self.left = None
        self.right = None

class Solution:
    def LeftView(self, root):
        result = []
        self._leftViewUtil(root, 0, result)
        return result

    def _leftViewUtil(self, node, level, result):
        if node is None:
            return
        
   
        if level == len(result):
            result.append(node.data)

        self._leftViewUtil(node.left, level + 1, result)
        self._leftViewUtil(node.right, level + 1, result)
