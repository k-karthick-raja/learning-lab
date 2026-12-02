# Dijkstra Algorithm

# https://www.geeksforgeeks.org/problems/implementing-dijkstra-set-1-adjacency-matrix/1


# Input: adj[][][] = [[[1, 1], [2, 6]], [[0, 1], [2, 3]], [[0, 6], [1, 3]]], src = 2
# Output: [4, 3, 0]
# Explanation:
# Shortest Paths:
# For 2 to 0 minimum distance will be 4. By following path 2 -> 1 -> 0
# For 2 to 1 minimum distance will be 3. By following path 2 -> 1
# For 2 to 2 minimum distance will be 0. By following path 2 -> 2


class Solution:

    def dijkstra(self, adj: list[list[list[int]]], src: int) -> list[int]:

        return 0


if __name__ == "__main__":
    solution = Solution()
    print(
        solution.dijkstra([[[1, 1], [2, 6]], [[0, 1], [2, 3]], [[0, 6], [1, 3]]], 2)
    )  #
