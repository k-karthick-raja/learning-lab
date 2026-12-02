# 230. Kth Smallest Element in a BST
# https://leetcode.com/problems/kth-smallest-element-in-a-bst/description/


# Input: root = [3,1,4,null,2], k = 1
# Output: 1

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "Day-01"))

from create_binary_tree import NewBinaryTree, TreeNode


class Solution:

    def kthSmallest(self, root: TreeNode | None, k: int) -> int:

        result = []

        def travers(node):

            if node is None:
                return

            travers(node.left)
            result.append(node.val)
            travers(node.right)

        travers(root)
        return result[k - 1]


if __name__ == "__main__":
    solution = Solution()
    bt = NewBinaryTree()
    bt.create_tree([5,3,6,2,4,None,None,1])
    print(solution.kthSmallest(bt.root, 3))  #
