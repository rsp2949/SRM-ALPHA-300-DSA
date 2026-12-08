class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None
class MyDoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
    def get(self, index):
        if index < 0 or index >= self.size:
            return -1
        if index < self.size // 2:
            current = self.head
            for _ in range(index):
                current = current.next
        else:
            current = self.tail
            for _ in range(self.size - 1 - index):
                current = current.prev
        return current.val
    def addAtHead(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.size += 1
    def addAtTail(self, val):
        new_node = Node(val)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
    def addAtIndex(self, index, val):
        if index < 0:
            index = 0
        if index > self.size:
            return
        if index == 0:
            self.addAtHead(val)
            return
        if index == self.size:
            self.addAtTail(val)
            return
        if index < self.size // 2:
            current = self.head
            for _ in range(index):
                current = current.next
        else:
            current = self.tail
            for _ in range(self.size - 1 - index):
                current = current.prev
        new_node = Node(val)
        previous = current.prev
        new_node.prev = previous
        new_node.next = current
        previous.next = new_node
        current.prev = new_node
        self.size += 1
    def deleteAtIndex(self, index):
        if index < 0 or index >= self.size:
            return
        if index < self.size // 2:
            current = self.head
            for _ in range(index):
                current = current.next
        else:
            current = self.tail
            for _ in range(self.size - 1 - index):
                current = current.prev
        if current.prev:
            current.prev.next = current.next
        else:
            self.head = current.next
        if current.next:
            current.next.prev = current.prev
        else:
            self.tail = current.prev
        self.size -= 1
