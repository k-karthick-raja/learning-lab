# Directed Graph Cycle

# https://www.geeksforgeeks.org/problems/detect-cycle-in-a-directed-graph/1


# Input: adj = [[1], [2], [0, 3], []]
# Output: true
# Explanation: The diagram clearly shows a cycle 0 -> 1 -> 2 -> 0


class Solution:

    def isCyclic(self, adj: list[list[int]]) -> bool:
        # code here

        V = len(adj)
        visited = [False] * V
        pathVisited = [False] * V

        def dfs(node):
            visited[node] = True
            pathVisited[node] = True

            for neighbour in adj[node]:
                if not visited[neighbour]:
                    if dfs(neighbour):
                        return True
                elif pathVisited[neighbour]:
                    return True

            pathVisited[node] = False
            return False

        for i in range(V):
            if not visited[i]:
                if dfs(i):
                    return True

        return False


if __name__ == "__main__":
    solution = Solution()
    print(solution.isCyclic([[1], [2], [0, 3], []]))  #
