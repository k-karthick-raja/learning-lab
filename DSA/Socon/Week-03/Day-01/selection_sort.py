# Selection Sort
# https://www.geeksforgeeks.org/problems/selection-sort/1

# Finding the minimum and swapping from starting

# Input: arr[] = [4, 1, 3, 9, 7]
# Output: [1, 3, 4, 7, 9]
# Explanation: Maintain sorted (in bold) and unsorted subarrays. 
# Select 1. Array becomes 1 4 3 9 7. 
# Select 3. Array becomes 1 3 4 9 7. 
# Select 4. Array becomes 1 3 4 9 7. 
# Select 7. Array becomes 1 3 4 7 9. 
# Select 9. Array becomes 1 3 4 7 9.


class Solution:

    def selectionSort(self, arr):

        return 0
    

if __name__ == "__main__":
    solution = Solution()
    print(solution.selectionSort([4, 1, 3, 9, 7])) # O(n^2)
