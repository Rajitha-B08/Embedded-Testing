
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def split_circular_list(head):

    if head is None or head.next == head:
        return head, None

    slow = head
    fast = head

    # Find middle node
    while fast.next != head and fast.next.next != head:
        slow = slow.next
        fast = fast.next.next

    # Set second half head
    head2 = slow.next

    # Make first half circular
    slow.next = head

    # Make second half circular
    temp = head2

    while temp.next != head:
        temp = temp.next

    temp.next = head2

    return head, head2


def display(head):

    if head is None:
        print("Empty")
        return

    temp = head

    while True:
        print(temp.data, end=" -> ")
        temp = temp.next

        if temp == head:
            break

    print("(back to head)")


# Create circular linked list
head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)
head.next.next.next.next.next = head

first, second = split_circular_list(head)

print("First Half:")
display(first)

print("Second Half:")
display(second)
