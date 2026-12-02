# 94. Binary Tree Inorder Traversal
# https://leetcode.com/problems/binary-tree-inorder-traversal/description/

# Input: root = [1,null,2,3]
# Output: [1,3,2]

from create_binary_tree import NewBinaryTree, TreeNode


class Solution:

    def inorderTraversal(self, root: TreeNode | None) -> list[int]:

        result = []

        def travers(node):

            if node is None:
                return

            travers(node.left)
            result.append(node.val)
            travers(node.right)

        travers(root)

        return result


if __name__ == "__main__":
    solution = Solution()
    bt = NewBinaryTree()
    bt.create_tree([1, None, 2, 3])
    print(solution.inorderTraversal(bt.root))  #
