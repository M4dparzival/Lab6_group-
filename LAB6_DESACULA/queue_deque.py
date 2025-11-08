class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def enqueue(self, data):
        new_node = Node(data)
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        self.size += 1

    def dequeue(self):
        if self.front is None:
            return None
        dequeued = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.size -= 1
        return dequeued

    def display(self):
        current = self.front
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        return " -> ".join(elements) if elements else "Queue is empty"

class Deque:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def push_front(self, data):
        new_node = Node(data)
        if self.front is None:
            self.front = self.rear = new_node
        else:
            new_node.next = self.front
            self.front = new_node
        self.size += 1

    def push_back(self, data):
        new_node = Node(data)
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        self.size += 1

    def pop_front(self):
        if self.front is None:
            return None
        popped = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.size -= 1
        return popped

    def pop_back(self):
        if self.rear is None:
            return None
        if self.front == self.rear:
            popped = self.rear.data
            self.front = self.rear = None
        else:
            current = self.front
            while current.next != self.rear:
                current = current.next
            popped = self.rear.data
            self.rear = current
            self.rear.next = None
        self.size -= 1
        return popped

    def display(self):
        current = self.front
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        return " -> ".join(elements) if elements else "Deque is empty"
