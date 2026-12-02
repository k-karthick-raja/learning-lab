# Topological Sort - Kahn's Algorithm

# https://www.geeksforgeeks.org/problems/topological-sort/1


# Input: adj[][] = [[], [0], [0], [0]]
# Output: true
# Explanation: The output true denotes that the order is valid. 
# Few valid Topological orders for the given graph are:
# [3, 2, 1, 0]
# [1, 2, 3, 0]
# [2, 3, 1, 0]

# 207, 210


class Solution:

    def topoSort(self, adj: list[list[int]]) -> list[int]:

        return 0


if __name__ == "__main__":
    solution = Solution()
    print(solution.topoSort([[], [0], [0], [0]]))  #
