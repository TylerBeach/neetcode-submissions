class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

class LinkedList:
    
    def __init__(self):
        self.head = Node(-1)
        self.tail = self.head

    def get(self, index: int) -> int:
        curr = self.head.next
        i = 0
        while curr:
            if i == index:
                return curr.value

            curr = curr.next
            i += 1
        return -1 


    def insertHead(self, val: int) -> None:
        new_head = Node(val)
        new_head.next = self.head.next
        self.head.next = new_head

        # empty list case
        if not new_head.next:
            self.tail = new_head



    def insertTail(self, val: int) -> None:
        self.tail.next = Node(val)
        self.tail = self.tail.next


    def remove(self, index: int) -> bool:
        curr = self.head
        i = 0

        # we get the node before index node then point that node to the one past index node
        # [-1 x x x]
        #         ^ 
        #         3   
        while i < index and curr:
            i += 1
            curr = curr.next

        # we iterated to find the index-1 node
        if curr and curr.next:
            if curr.next == self.tail:
                self.tail = curr
            curr.next = curr.next.next
            return True
        return False




    def getValues(self) -> List[int]:
        res = []
        curr = self.head.next

        while curr:
            res.append(curr.value)
            curr = curr.next
        return res




