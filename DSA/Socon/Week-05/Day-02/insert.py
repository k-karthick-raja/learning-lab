# 701. Insert into a Binary Search Tree
# https://leetcode.com/problems/insert-into-a-binary-search-tree/description/


# Input: root = [4,2,7,1,3], val = 5
# Output: [4,2,7,1,3,5]

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "Day-01"))

from create_binary_tree import NewBinaryTree, TreeNode


class Solution:

    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:

        if root is None:
            return TreeNode(val)

        if val < root.val:
            root.left = self.insertIntoBST(root.left, val)
        else:
            root.right = self.insertIntoBST(root.right, val)

        return root


if __name__ == "__main__":
    solution = Solution()
    bt = NewBinaryTree()
    bt.create_tree([4, 2, 7, 1, 3])
    print(bt.print_tree(solution.insertIntoBST(bt.root, 5)))  #
