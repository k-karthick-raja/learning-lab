# 700. Search in a Binary Search Tree
# https://leetcode.com/problems/search-in-a-binary-search-tree/description/

# Input: root = [4,2,7,1,3], val = 2
# Output: [2,1,3]

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "Day-01"))

from create_binary_tree import NewBinaryTree, TreeNode


class Solution:

    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:

        if root is None:
            return

        if root.val == val:
            return root
        elif root.val < val:
            return self.searchBST(root.right, val)
        else:
            return self.searchBST(root.left, val)


if __name__ == "__main__":
    solution = Solution()
    bt = NewBinaryTree()
    bt.create_tree([4, 2, 7, 1, 3])
    print(bt.print_tree(solution.searchBST(bt.root, 2)))  #
