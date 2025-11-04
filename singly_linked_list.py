class Node:
    def __init__(self, data):
        self.data = data
        self.next: 'Node | None' = None

class SinglyLinkedList:
    def __init__(self):
        self.head: 'Node | None' = None

    def is_empty(self):
        return self.head is None

    def insert_at_front(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def delete_first(self):
        if self.is_empty():
            return
        assert self.head is not None
        self.head = self.head.next

    def delete_last(self):
        if self.is_empty():
            return
        assert self.head is not None
        if self.head.next is None:
            self.head = None
            return
        current = self.head
        while current.next is not None and current.next.next is not None:
            current = current.next
        current.next = None

    def delete_item(self, value):
        if self.is_empty():
            return
        assert self.head is not None
        if self.head.data == value:
            self.head = self.head.next
            return
        current = self.head
        while current.next is not None and current.next.data != value:
            current = current.next
        if current.next is not None:
            current.next = current.next.next

    def remove_all(self, value):
        while self.head and self.head.data == value:
            self.head = self.head.next
        current = self.head
        while current and current.next:
            if current.next.data == value:
                current.next = current.next.next
            else:
                current = current.next

    def display(self):
        current = self.head
        output = "Head"
        while current:
            output += f" -> {current.data}"
            current = current.next
        output += " -> None"
        print(output)

    def display_reverse_nr(self):
        stack = []
        current = self.head
        while current:
            stack.append(current.data)
            current = current.next
        print("None", end="")
        while stack:
            print(f" <- {stack.pop()}", end="")
        print(" <- Head")

    def build_list_forward(self, values):
        for value in values:
            self.insert_at_end(value)

    def build_list_backward(self, values):
        for value in values:
            self.insert_at_front(value)
