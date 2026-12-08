class Solution:
    def connect(self, root: 'Node') -> 'Node':
        if not root:
            return root

        queue = [root]

        while queue:
            size = len(queue)

            for i in range(size):
                node = queue.pop(0)

                # Connect the current node to the next node in this level
                if i < size - 1:
                    node.next = queue[0]

                # Add children for the next level
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

        return root

# Time Complexity: O(n) - We visit every node once.
# Space Complexity: O(n) - The queue can hold up to one level of nodes.