from singly_linked_list import SinglyLinkedList

def test_singly_linked_list():
    print("__Build a forward list--")
    lst = SinglyLinkedList()
    lst.build_forward_list([10, 20, 30, 40, 50])
    lst.display()

    print("Delete the first node:")
    lst.remove(10)
    lst.display()

    print("Delete the last node:")
    lst.remove(50)
    lst.display()

    print("Delete an interior node:")
    lst.remove(30)
    lst.display()

    print("--Build a backward list--")
    lst2 = SinglyLinkedList()
    lst2.build_backward_list([10, 20, 30, 40, 50])
    lst2.display()

    print("Delete the first node:")
    lst2.remove(50)
    lst2.display()

    print("Delete the last node:")
    lst2.remove(10)
    lst2.display()

    print("Delete an interior node:")
    lst2.remove(30)
    lst2.display()

    print("--Non-recursive reverse print test--")
    lst3 = SinglyLinkedList()
    lst3.build_forward_list([10, 20, 30, 40, 50])
    print("Insertion order:")
    lst3.display()
    print("Reverse order (recursive):")
    lst3.disply_reverse()
    print("Reverse order (non-recursive):")
    lst3.display_reverse_nr()

    print("--Remove all Test--")
    lst4 = SinglyLinkedList()
    lst4.build_forward_list([1, 2, 4, 6, 1, 3, 6])
    print("Original list:")
    lst4.display()
    print("Removing 1 and all duplicates:")
    lst4.remove_all(1)
    lst4.display()
    print("Removing 6 and all duplicates:")
    lst4.remove_all(6)
    lst4.display()

if __name__ == "__main__":
   test_singly_linked_list()