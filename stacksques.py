# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Circular Queue using linked list
class CircularQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Enqueue: add element at the rear
    def enqueue(self, data):
        new_node = Node(data)
        if self.front is None:  # Queue is empty
            self.front = new_node
            self.rear = new_node
            new_node.next = self.front  # Circular link
        else:
            self.rear.next = new_node
            self.rear = new_node
            self.rear.next = self.front  # Maintain circular link

    # Dequeue: remove element from the front
    def dequeue(self):
        if self.front is None:  # Queue is empty
            print("Queue Underflow")
            return None
        data = self.front.data
        if self.front == self.rear:  # Only one element
            self.front = None
            self.rear = None
        else:
            self.front = self.front.next
            self.rear.next = self.front  # Maintain circular link
        return data

    # Peek: view the front element
    def peek(self):
        if self.front is None:
            print("Queue is empty")
            return None
        return self.front.data

    # Check if queue is empty
    def is_empty(self):
        return self.front is None

    # Display all elements
    def display(self):
        if self.front is None:
            print("Queue is empty")
            return
        temp = self.front
        while True:
            print(temp.data, end=" -> ")
            temp = temp.next
            if temp == self.front:
                break
        print("(back to front)")

# Example usage
cq = CircularQueue()
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.display()          # 10 -> 20 -> 30 -> (back to front)
print("Dequeued:", cq.dequeue())  # Dequeued: 10
cq.display()          # 20 -> 30 -> (back to front)
print("Peek:", cq.peek())         # Peek: 20