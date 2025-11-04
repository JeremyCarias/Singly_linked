from singly_linked_list import SinglyLinkedList

# Test the bugs
ll = SinglyLinkedList()

# Build a list for testing
ll.build_list_forward([1, 2, 3, 4, 5])

print("Testing display:")
ll.display()

print("\nTesting display_reverse_nr (BUG - will print ' <- Head' multiple times):")
ll.display_reverse_nr()

print("\n\nTesting empty list edge cases:")
empty_ll = SinglyLinkedList()

print("Deleting from empty list (should not crash):")
empty_ll.delete_last()
empty_ll.delete_first()
empty_ll.delete_item(5)

print("Testing single element list:")
single_ll = SinglyLinkedList()
single_ll.insert_at_front(10)
print("Before delete_last:")
single_ll.display()
single_ll.delete_last()
print("After delete_last:")
single_ll.display()
