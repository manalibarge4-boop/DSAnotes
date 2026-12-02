
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Insert element into Queue
    def enqueue(self, data):
        new_node = Node(data)

        if self.rear is None:
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

        print(data, "inserted into Queue")

    # Remove element from Queue
    def dequeue(self):
        if self.front is None:
            print("Queue is Empty")
            return

        temp = self.front
        print(temp.data, "deleted from Queue")

        self.front = self.front.next

        if self.front is None:
            self.rear = None

    # Display Queue elements
    def display(self):
        if self.front is None:
            print("Queue is Empty")
            return

        temp = self.front

        print("Queue elements:")

        while temp is not None:
            print(temp.data, end=" ")
            temp = temp.next

        print()


# Main Program
q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()

q.dequeue()

q.display()

q.enqueue(40)

q.display()
