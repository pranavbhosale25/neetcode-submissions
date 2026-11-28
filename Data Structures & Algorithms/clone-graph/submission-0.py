"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # nodes from 1 to n 
        if node is None:
            return None
        node_map = {}

        def explore(node):
            # check if in map
            if node.val in node_map.keys():
                return 
            # if not add node with a new one as value
            node_map[node.val] = Node(node.val, None)

            # for neighbors call explore
            for neighbor in node.neighbors:
                explore(neighbor)
        
        explore(node)
        # map created

        visited = [False] * (len(node_map)+1)
        def clone(node):
            if not visited[node.val]:
                visited[node.val] = True
                new_node = node_map[node.val]
                new_neighbors = []
                for neighbor in node.neighbors:
                    new_neighbors.append(node_map[neighbor.val])
                    clone(neighbor)
                new_node.neighbors = new_neighbors
        
        clone(node)
        return node_map[node.val]
                
                


        
        
        
        