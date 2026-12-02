# Linked List

- It is a data structure which consist of nodes chained together

- to use efficient way of inserstion and deletion

value - value of the current node
address -  next node's address

1. Singly Linked List

head - first node

not need to be contigious

Cant move backword

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

first = Node(10)
second = Node(20)
third = Node(30)

first.next = second
second.next = third
