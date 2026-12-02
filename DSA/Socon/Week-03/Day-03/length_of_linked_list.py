# Length of Linked List
# https://www.geeksforgeeks.org/problems/count-nodes-of-linked-list/1

# Input: head: 1 -> 2 -> 3 -> 4 -> 5
# Output: 5
# Explanation: Length of the linked list is 5, as there are 5 nodes present in it.

from create_linked_list import NewLinkedList


class Solution:

    def getCount(self, head):

        count = 0

        while head is not None:
            head = head.next
            count += 1
        return count


if __name__ == "__main__":
    solution = Solution()
    ll = NewLinkedList()
    ll.append_many([4, 1, 3, 9, 7])
    print(solution.getCount(ll.head))
