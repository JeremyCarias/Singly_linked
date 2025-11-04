class Node:
    def __init__(self, data: int):
        self.data: int = data
        self.next: 'Node | None' = None

class SinglyLinkedList:
    def __init__(self):
        self.head: Node | None = None

    def is_empty(self) -> bool:
        return self.head is None

    def insert_at_head(self, data: int) -> None:
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_tail(self, data: int) -> None:
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
        else:
            current = self.head
            assert current is not None
            while current.next is not None:
                current = current.next
            current.next = new_node

    def delete_first(self) -> None:
        if not self.is_empty():
            assert self.head is not None
            self.head = self.head.next

    def delete_last(self) -> None:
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

    def delete_value(self, value: int) -> None:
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

    def remove_all(self, value: int) -> None:
        while self.head is not None and self.head.data == value:
            self.head = self.head.next
        current = self.head
        while current is not None and current.next is not None:
            if current.next.data == value:
                current.next = current.next.next
            else:
                current = current.next

    def display(self) -> None:
        current = self.head
        print("Head", end=" -> ")
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def display_reverse_nr(self) -> None:
        stack: list[int] = []
        current = self.head
        while current:
            stack.append(current.data)
            current = current.next
        print("None", end="")
        while stack:
            print(f" <- {stack.pop()}", end="")
        print(" <- Head")

    def build_list_forward(self, values: list[int]) -> None:
        for value in values:
            self.insert_at_tail(value)

    def build_list_backward(self, values: list[int]) -> None:
        for value in values:
            self.insert_at_head(value)

    def insert_at_front(self, data: int) -> None:
        self.insert_at_head(data)

    def insert_at_end(self, data: int) -> None:
        self.insert_at_tail(data)

    def delete_item(self, value: int) -> None:
        self.delete_value(value)
