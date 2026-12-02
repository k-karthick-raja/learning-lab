# 145. Binary Tree Postorder Traversal
# https://leetcode.com/problems/binary-tree-postorder-traversal/description/

# Input: root = [1,null,2,3]
# Output: [3,2,1]

from create_binary_tree import NewBinaryTree, TreeNode


class Solution:

    def postorderTraversal(self, root: TreeNode | None) -> list[int]:

        result = []

        def travers(node):

            if node is None:
                return

            travers(node.left)
            travers(node.right)
            result.append(node.val)

        travers(root)

        return result
    

if __name__ == "__main__":
    solution = Solution()
    bt = NewBinaryTree()
    bt.create_tree([1,None,2,3])
    print(solution.postorderTraversal(bt.root)) # 
