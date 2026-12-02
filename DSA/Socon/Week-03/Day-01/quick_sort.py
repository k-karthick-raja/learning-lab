# Quick Sort
# https://www.geeksforgeeks.org/problems/merge-sort/1

# Divide and Conquring

# 1. Pick a pivot and place it at its correct position in sorted array
# 2. placing the smaller elemnets than pivot on left and greater is right
# pivot - pick any element randomly in array

# Input: arr[] = [4, 1, 3, 9, 7]
# Output: [1, 3, 4, 7, 9]
# Explanation: After sorting, all elements are arranged in ascending order.


class Solution:

    def quickSort(self, arr, low, high):

        return 0
    
    def partition(self, arr, low, high):
        return 0
    

if __name__ == "__main__":
    solution = Solution()
    print(solution.quickSort([4, 1, 3, 9, 7])) # O(nlogn) // Space O(1)
