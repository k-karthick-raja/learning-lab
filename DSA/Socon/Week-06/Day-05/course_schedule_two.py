# 210. Course Schedule II

# https://leetcode.com/problems/course-schedule-ii/description/


# Input: numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]
# Output: [0,2,1,3]
# Explanation: There are a total of 4 courses to take. 
# To take course 3 you should have finished both courses 1 and 2. 
# Both courses 1 and 2 should be taken after you finished course 0.
# So one correct course order is [0,1,2,3]. Another correct ordering is [0,2,1,3].


class Solution:

    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:

        return 0


if __name__ == "__main__":
    solution = Solution()
    print(solution.findOrder(4, [[1,0],[2,0],[3,1],[3,2]]))  #
