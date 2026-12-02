# 144. Binary Tree Preorder Traversal
# https://leetcode.com/problems/binary-tree-preorder-traversal/description/

# Input: root = [1,null,2,3]
# Output: [1,2,3]

from create_binary_tree import NewBinaryTree, TreeNode


class Solution:

    def preorderTraversal(self, root: TreeNode | None) -> list[int]:

        result = []

        def travers(node):

            if node is None:
                return

            result.append(node.val)

            travers(node.left)
            travers(node.right)

        travers(root)

        return result
    

if __name__ == "__main__":
    solution = Solution()
    bt = NewBinaryTree()
    bt.create_tree([1,None,2,3])
    print(solution.preorderTraversal(bt.root)) # 
