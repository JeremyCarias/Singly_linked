from singly_linked_list import  SinglyLinkedList

print("-Build a forward list")
sll = SinglyLinkedList()
sll.build_list_forward([10, 20, 30, 40, 50])
sll.display()

print("Delete first node:", end=" ")
sll.delete_first()
sll.display()

print("Delete last node:", end=" ")
sll.delete_last()
sll.display()

print("Delete interior node:", end=" ")
sll.delete_item(30)
sll.display()

print("\n-- Build a backward list")
sll2 = SinglyLinkedList()
sll2.build_list_backward([10, 20, 30, 40, 50])
sll2.display()

print("Delete first node:", end=" ")
sll2.delete_first()
sll2.display()

print("Delete last node:", end=" ")
sll2.delete_last()
sll2.display()

print("Delete interior node:", end=" ")
sll2.delete_item(30)
sll2.display()

print("\n-- Non recursive reverse display test --") 
sll3 = SinglyLinkedList()
sll3.build_list_forward([10, 20, 30, 40, 50])
print("Insertion order:", end=" ")
sll3.display()
print("Reverse order:", end=" ")
sll3.display_reverse_nr()

print("\n-- Remove all test --")
sll4 = SinglyLinkedList()
sll4.build_list_forward([10, 20, 30, 40, 50, 30, 30, 30, 30, 30])
print("Original list:", end=" ")
sll4.display()
print("Removing 1 and all duplicates:", end=" ")
sll4.remove_all(1)
sll4.display()
print("Removing 6 and all duplicates:", end=" ")
sll4.display()