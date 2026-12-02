class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class NewLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def append_many(self, values):
        for value in values:
            self.append(value)

    def display(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

    def printList(self, head):
        arr = []
        while head is not None:
            arr.append(head.data)
            head = head.next
        arr.append(None)
        return arr
