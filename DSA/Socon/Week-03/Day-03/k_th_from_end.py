# Kth from End of Linked List
# https://www.geeksforgeeks.org/problems/nth-node-from-end-of-linked-list/1

# Input: head: 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9, k = 2
# Output: 8
# Explanation: The 2nd node from end is 8.

from create_linked_list import NewLinkedList


class Solution:

    def getKthFromLast(self, head, k):

        count = 0

        current = head

        while current is not None:
            current = current.next
            count += 1

        end = count - k
        endNode = head

        for i in range(end):
            endNode = endNode.next

        return endNode.data


if __name__ == "__main__":
    solution = Solution()
    ll = NewLinkedList()
    ll.append_many([1, 2, 3, 4, 5, 6, 7, 8, 9])
    print(solution.getKthFromLast(ll.head, 2))
