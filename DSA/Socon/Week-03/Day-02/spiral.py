# 54. Spiral Matrix
# https://leetcode.com/problems/spiral-matrix/description/

# Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
# Output: [1,2,3,6,9,8,7,4,5]


class Solution:

    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:

        row = len(matrix)
        col = len(matrix[0])
        arr = []

        top = left = 0
        bottom = row - 1
        right = col - 1

        while left <= right and top <= bottom:

            for i in range(left, right + 1):
                arr.append(matrix[top][i])
            top += 1

            for j in range(top, bottom + 1):
                arr.append(matrix[j][right])
            right -= 1

            if top <= bottom:
                for k in range(right, left - 1, -1):
                    arr.append(matrix[bottom][k])
                bottom -= 1

            if left <= right:
                for l in range(bottom, top - 1, -1):
                    arr.append(matrix[l][left])
                left += 1

        return arr


if __name__ == "__main__":
    solution = Solution()
    print(solution.spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))  #
