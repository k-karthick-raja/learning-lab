# 102. Binary Tree Level Order Traversal
# https://leetcode.com/problems/binary-tree-level-order-traversal/description/

# Input: root = [3,9,20,null,null,15,7]
# Output: [[3],[9,20],[15,7]]

from create_binary_tree import NewBinaryTree, TreeNode


class Solution:

    def levelOrder(self, root: TreeNode | None) -> list[int]:

        ansList = []

        def travers(depth, root, ansList):

            if root is None:
                return

            if depth == len(ansList):
                ansList.append([])

            ansList[depth].append(root.val)

            travers(depth + 1, root.left, ansList)
            travers(depth + 1, root.right, ansList)

        travers(0, root, ansList)
        return ansList


if __name__ == "__main__":
    solution = Solution()
    bt = NewBinaryTree()
    bt.create_tree([3, 9, 20, None, None, 15, 7])
    print(solution.levelOrder(bt.root))  #
