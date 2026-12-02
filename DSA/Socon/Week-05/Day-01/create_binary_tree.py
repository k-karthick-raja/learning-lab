class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class NewBinaryTree:
    def __init__(self):
        self.root = None

    def create_tree(self, values):
        """
        Creates a binary tree from level-order values.
        None represents an empty node.
        """
        if not values:
            self.root = None
            return

        self.root = TreeNode(values[0])
        queue = [self.root]
        i = 1

        while queue and i < len(values):
            current = queue.pop(0)

            # Create left child
            if i < len(values) and values[i] is not None:
                current.left = TreeNode(values[i])
                queue.append(current.left)
            i += 1

            # Create right child
            if i < len(values) and values[i] is not None:
                current.right = TreeNode(values[i])
                queue.append(current.right)
            i += 1

    def print_tree(self, root):
        if root is None:
            print([])
            return

        result = []
        queue = [root]

        while queue:
            current = queue.pop(0)

            if current is None:
                result.append(None)
                continue

            result.append(current.val)
            queue.append(current.left)
            queue.append(current.right)

        # Remove trailing None values
        while result and result[-1] is None:
            result.pop()

        return result
