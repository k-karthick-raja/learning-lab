# 207. Course Schedule

# https://leetcode.com/problems/course-schedule/description/


# Input: numCourses = 2, prerequisites = [[1,0],[0,1]]
# Output: false
# Explanation: There are a total of 2 courses to take. 
# To take course 1 you should have finished course 0, 
# and to take course 0 you should also have finished course 1. So it is impossible.


class Solution:

    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:

        return 0


if __name__ == "__main__":
    solution = Solution()
    print(solution.canFinish(2, [[1,0],[0,1]]))  #
