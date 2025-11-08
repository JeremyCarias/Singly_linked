class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    class EmptyListException(Exception):
        pass

    class NodeNotFoundException(Exception):
        pass

    def __init__(self):
       self.head = None
       self.tail = None
       self.count = 0

    def build_forward_list(self, iterable):
        for item in iterable: 
            self.append(item)

    def build_backward_list(self, iterable):
        for item in iterable:
            self.prepend(item)

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.count += 1

    def prepend(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        if self.tail is None:
            self.tail = new_node
        self.count += 1

    def insert_after(self, after_value, new_value):
        if self.head is None:
            raise SinglyLinkedList.EmptyListException()
        current = self.head
        while current  and current.data != after_value:
            current = current.next
        if current is None:
           raise SinglyLinkedList.NodeNotFoundException()
        new_node = Node(new_value)
        new_node.next = current.next
        current.next = new_node
        if current == self.tail:
            self.tail = new_node
        self.count += 1

    def remove(self, value):
        if self.head is None:
            raise  SinglyLinkedList.EmptyListException()
        current = self.head
        previous = None
        while current and current.data != value:
            previous = current 
            current = current.next
        if current is None:
            raise SinglyLinkedList.NodeNotFoundException()
        if  previous is None:
            self.head = current.next
        else: 
            previous.next = current.next 
        if current == self.tail:
            self.tail = previous
        self.count -= 1
                       
    def remove_all(self, value):
        current = self.head
        previous = None
        while current:
            if current.data == value:
                if previous is None:
                    self.head = current.next
                    if current == self.tail:
                        self.tail = None
                    current = self.head
                else:
                     previous.next = current.next
                     if current == self.tail:
                         self.tail = previous
                     current = previous.next
                self.count -= 1
            else:
                previous = current  
                current = current.next    

    def display(self):
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print("Head -> " + " -> ".join(elements) +" -> None")

    def disply_reverse(self):
        def reverse_recursive(node):
            if node is None:
                return []
            return reverse_recursive(node.next) + [node.data]
        elements = reverse_recursive(self.head)
        print("None <- " + " <- ".join(map(str, elements)) + " <- Head")

    def display_reverse_nr(self):
        stack = []
        current = self.head
        while current:
            stack.append(current.data)
            current = current.next
        elements = [str(x) for x in reversed(stack)]
        print("None <- " + " <- ".join(elements) + " <- Head")

    def __iter__(self):
        current = self.head  
        while current:
            yield current.data
            current = current.next

    def __len__(self):
        return self.count

    # Aliases for backward compatibility with tests
    def build_list_forward(self, iterable):
        self.build_forward_list(iterable)

    def build_list_backward(self, iterable):
        self.build_backward_list(iterable)

    def insert_at_front(self, value):
        self.prepend(value)

    def insert_at_end(self, value):
        self.append(value)

    def delete_first(self):
        if self.head is None:
            return
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.count -= 1

    def delete_last(self):
        if self.head is None:
            return
        if self.head.next is None:
            self.head = self.tail = None
            self.count -= 1
            return
        current = self.head
        while current.next and current.next.next:
            current = current.next
        current.next = None
        self.tail = current
        self.count -= 1

    def delete_item(self, value):
        try:
            self.remove(value)
        except (SinglyLinkedList.EmptyListException, SinglyLinkedList.NodeNotFoundException):
            pass