"""VSA-LAB-3: Sıfırdan qurulmuş verilənlər strukturları üçün əsas modul."""

import time


class ListNode:
    """Əlaqəli siyahı və stek üçün əsas düyün sinfi."""

    def __init__(self, value):
        self.value = value
        self.next = None


class SinglyLinkedList:
    """Sıfırdan yazılmış Singly Linked List."""

    def __init__(self):
        self.head = None
        self.size = 0

    def insert_front(self, value):
        node = ListNode(value)
        node.next = self.head
        self.head = node
        self.size += 1

    def insert_back(self, value):
        node = ListNode(value)
        self.size += 1
        if self.head is None:
            self.head = node
            return
        curr = self.head
        while curr.next is not None:
            curr = curr.next
        curr.next = node

    def delete_value(self, target):
        curr = self.head
        prev = None
        while curr is not None:
            if curr.value == target:
                if prev is None:
                    self.head = curr.next
                else:
                    prev.next = curr.next
                self.size -= 1
                return True
            prev = curr
            curr = curr.next
        return False

    def search(self, target):
        curr = self.head
        index = 0
        while curr is not None:
            if curr.value == target:
                return index
            curr = curr.next
            index += 1
        return -1

    def to_list(self):
        items = []
        curr = self.head
        while curr is not None:
            items.append(curr.value)
            curr = curr.next
        return items


class LinkedStack:
    """LIFO prinsipinə əsaslanan Stack (sıfırdan)."""

    def __init__(self):
        self.top = None
        self.size = 0

    def push(self, value):
        node = ListNode(value)
        node.next = self.top
        self.top = node
        self.size += 1

    def pop(self):
        if self.top is None:
            return None
        removed = self.top
        self.top = self.top.next
        removed.next = None
        self.size -= 1
        return removed.value

    def peek(self):
        return self.top.value if self.top is not None else None


class LinkedQueue:
    """FIFO prinsipinə əsaslanan Queue (front və rear istinadları ilə)."""

    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def enqueue(self, value):
        node = ListNode(value)
        self.size += 1
        if self.rear is None:
            self.front = node
            self.rear = node
            return
        self.rear.next = node
        self.rear = node

    def dequeue(self):
        if self.front is None:
            return None
        removed = self.front
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        removed.next = None
        self.size -= 1
        return removed.value

    def peek(self):
        return self.front.value if self.front is not None else None


def run_benchmark(n=1000):
    """Əməliyyatların icra vaxtını (ms) ölçür."""
    sll = SinglyLinkedList()
    t0 = time.perf_counter()
    for i in range(n):
        sll.insert_back(i)
    insert_ms = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    sll.search(n - 1)
    search_ms = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    sll.delete_value(n - 1)
    delete_ms = (time.perf_counter() - t0) * 1000

    stack = LinkedStack()
    t0 = time.perf_counter()
    for i in range(n):
        stack.push(i)
    push_ms = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    for _ in range(n):
        stack.pop()
    pop_ms = (time.perf_counter() - t0) * 1000

    queue = LinkedQueue()
    t0 = time.perf_counter()
    for i in range(n):
        queue.enqueue(i)
    enq_ms = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    for _ in range(n):
        queue.dequeue()
    deq_ms = (time.perf_counter() - t0) * 1000

    print(f"Ölçü (n={n}):")
    print(f"  SLL -> Insert: {insert_ms:.4f} ms | Search: {search_ms:.4f} ms | Delete: {delete_ms:.4f} ms")
    print(f"  Stack -> Push: {push_ms:.4f} ms | Pop: {pop_ms:.4f} ms")
    print(f"  Queue -> Enqueue: {enq_ms:.4f} ms | Dequeue: {deq_ms:.4f} ms")


def main():
    sll = SinglyLinkedList()
    for val in [10, 20, 30]:
        sll.insert_back(val)
    sll.insert_front(5)
    print("Singly Linked List:", sll.to_list())
    print("20-nin indeksi:", sll.search(20))
    sll.delete_value(20)
    print("20 silindikdən sonra:", sll.to_list())

    stack = LinkedStack()
    stack.push("Səhifə 1")
    stack.push("Səhifə 2")
    print("Stack peek:", stack.peek(), "| pop:", stack.pop())

    queue = LinkedQueue()
    queue.enqueue("İş 1")
    queue.enqueue("İş 2")
    print("Queue peek:", queue.peek(), "| dequeue:", queue.dequeue())

    print()
    for count in (100, 1000, 10000):
        run_benchmark(count)


if __name__ == "__main__":
    main()
