class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        node_map = {}

        def clone(node):
            if node.val in node_map:
                return node_map[node.val]

            new_node = Node(node.val)
            node_map[node.val] = new_node

            for neighbor in node.neighbors:
                new_node.neighbors.append(clone(neighbor))

            return new_node

        return clone(node)