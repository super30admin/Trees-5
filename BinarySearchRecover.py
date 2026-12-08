#In a valid BST, inorder traversal gives values in sorted order. If two nodes are swapped, the order becomes incorrect. We find those two nodes and swap their values back.

class Solution:
    def recoverTree(self, root: Optional[TreeNode]) -> None:
        self.first = None
        self.second = None
        self.prev = None

        def inorder(node):
            if not node:
                return

            inorder(node.left)

            # Check if the current value is smaller than the previous value
            if self.prev and self.prev.val > node.val:
                if not self.first:
                    self.first = self.prev
                self.second = node

            self.prev = node

            inorder(node.right)

        inorder(root)

        # Swap the two incorrect values to fix the BST
        self.first.val, self.second.val = self.second.val, self.first.val

# Time Complexity: O(n) - We visit every node once.
# Space Complexity: O(h) - Recursion stack, where h is the tree height.