from singly_linked_list  import SinglyLinkedList, Node

class SplitEvens0dds(SinglyLinkedList):

    def split_even_odds(self):

        even_list = SinglyLinkedList()
        odds_list = SinglyLinkedList()

        current = self.head
        while current:
            next_node = current.next
            current.next = None

            if current.data % 2 == 0:
                if even_list.head is None:  # even_list is empty
                    even_list.head = even_list.tail = current
                else:
                    even_list.tail.next = current
                    even_list.tail = current

            else:
                if odds_list.head is None:
                    odds_list.head = odds_list.tail = current
                else:
                    odds_list.tail.next = current
                    odds_list.tail = current

            current = next_node

        self.head = None
        self.tail = None

        return even_list, odds_list
                  