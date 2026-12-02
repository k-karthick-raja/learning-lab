# 206. Reverse Linked List
# https://leetcode.com/problems/reverse-linked-list/description/

# Input: head = [1,2,3,4,5]
# Output: [5,4,3,2,1]

from create_linked_list import NewLinkedList, Node


class Solution:

    def reverseList(self, head: Node | None) -> Node | None:

        previous = None

        while head is not None:

            nextNode = head.next
            head.next = previous
            previous = head
            head = nextNode

        return previous


if __name__ == "__main__":
    solution = Solution()
    ll = NewLinkedList()
    ll.append_many([1, 2, 3, 4, 5])
    print(ll.printList(solution.reverseList(ll.head)))
