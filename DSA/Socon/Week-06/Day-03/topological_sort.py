# Topological Sort

# It is a linear ordering of vertices indirected acyclic graph,
# such that for every directional edge u->v, vertex is appear before v

# https://www.geeksforgeeks.org/problems/topological-sort/1


# Input: adj[][] = [[], [0], [0], [0]]
# Output: true
# Explanation: The output true denotes that the order is valid. 
# Few valid Topological orders for the given graph are:
# [3, 2, 1, 0]
# [1, 2, 3, 0]
# [2, 3, 1, 0]


class Solution:

    def topoSort(self, adj: list[list[int]]) -> list[int]:

        V = len(adj)
        visited = [False] * V
        output = []

        def dfs(current):

            visited[current] = True

            for neighbour in adj[current]:

                if not visited[neighbour]:

                    dfs(neighbour)

            output.append(current)

        for i in range(V):

            if not visited[i]:
                dfs(i)

        return output[::-1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.topoSort([[], [0], [0], [0]]))  #
