class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
    def deleteLastNode(self):
        if self.tail is None:
            return None
        deleted = self.tail
        self.tail = deleted.prev
        if self.tail:
            self.tail.next = None
        else:
            self.head = None
        deleted.prev = None
        deleted.next = None
        return deleted
