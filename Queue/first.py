class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
class queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self,data):
        new_node = Node(10)

        if self.front is None:
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
        else:
            temp = self.front
            self.front = self.front.next

            if self.front is None:
                self.rear = None
            print("Deleted element:", temp.data)

    def display(self):
        if self.front is None:
            print("Queue is empty")
        else:
            temp = self.front
            while temp is not None:
                print(temp.data)
                temp = temp.next
    
    def reverse(self):
        temp_stack = stack()

        while self.front is not None:
            temp = self.front
            self.front = self.front.next
            temp_stack.push(temp.data)
        self.rear = None
        while not temp_stack.isempty():
            data = temp_stack.top.data
            temp_stack.pop()
            self.enqueue(data)
