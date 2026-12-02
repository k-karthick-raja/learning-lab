# 450. Delete Node in a BST
# https://leetcode.com/problems/delete-node-in-a-bst/description/


# Input: root = [5,3,6,2,4,null,7], key = 3
# Output: [5,4,6,2,null,null,7]
# Explanation: Given key to delete is 3. So we find the node with value 3 and delete it.
# One valid answer is [5,4,6,2,null,null,7], shown in the above BST.

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "Day-01"))

from create_binary_tree import NewBinaryTree, TreeNode


class Solution:

    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:

        return root


if __name__ == "__main__":
    solution = Solution()
    bt = NewBinaryTree()
    bt.create_tree([5, 3, 6, 2, 4, None, 7])
    print(bt.print_tree(solution.deleteNode(bt.root, 3)))  #
