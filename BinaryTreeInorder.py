class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        current = root

        while current:
            # If there is no left child, visit this node and move right
            if not current.left:
                result.append(current.val)
                current = current.right
            else:
                # Find the rightmost node in the left subtree
                predecessor = current.left
                while predecessor.right and predecessor.right != current:
                    predecessor = predecessor.right

                # Create a temporary link back to the current node
                if not predecessor.right:
                    predecessor.right = current
                    current = current.left
                else:
                    # Remove the temporary link and visit current
                    predecessor.right = None
                    result.append(current.val)
                    current = current.right

        return result

# Time Complexity: O(n) - Each node and temporary link is processed a constant number of times.
# Space Complexity: O(1) - No recursion or stack is used.

#Normal inorder traversal uses recursion or a stack. Morris Traversal lets us visit nodes without 
# either by temporarily connecting a node's predecessor back to the current node.