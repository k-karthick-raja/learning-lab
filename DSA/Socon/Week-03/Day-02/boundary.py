# Matrix Boundary Traversal
# https://www.geeksforgeeks.org/problems/boundary-traversal-of-matrix-1587115620/1

# Input: mat[][] = [[1, 2, 3, 4],
#                   [5, 6, 7, 8],
#                   [9, 10, 11, 12],
#                   [13, 14, 15,16]]
# Output: [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5]
# Explanation: The boundary traversal is: [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5]


class Solution:

    def boundaryTraversal(self, mat: list[list[int]]) -> list[int]:

        return 0


if __name__ == "__main__":
    solution = Solution()
    print(
        solution.boundaryTraversal(
            [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
        )
    )  #
