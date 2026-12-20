"""
Modul 1 - Xətti strukturlar (sıfırdan): Singly Linked List, Stack, Queue.

Heç bir hazır konteyner (deque, collections) istifadə olunmur.
Mürəkkəblik cədvəli REPORT.md Bölmə 4-dədir.
"""


class Node:
    """Tək istiqamətli siyahı düyünü."""

    __slots__ = ("value", "next")

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedList:
    """head və tail göstəricili Singly Linked List."""

    def __init__(self, iterable=None):
        self.head = None
        self.tail = None
        self._size = 0
        if iterable is not None:
            for item in iterable:
                self.push_back(item)

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def __iter__(self):
        cur = self.head
        while cur is not None:
            yield cur.value
            cur = cur.next

    def __repr__(self):
        return " -> ".join(repr(v) for v in self) or "(boş)"

    def push_front(self, value):
        """Əvvələ əlavə - O(1)."""
        node = Node(value, self.head)
        self.head = node
        if self.tail is None:
            self.tail = node
        self._size += 1

    def push_back(self, value):
        """Sona əlavə - O(1) (tail göstəricisi sayəsində)."""
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def pop_front(self):
        """Əvvəldən silmə - O(1). Boşdursa IndexError."""
        if self.head is None:
            raise IndexError("boş siyahıdan silmək olmaz")
        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return node.value

    def pop_back(self):
        """Sondan silmə - O(n): tail-dən əvvəlki düyünü tapmaq lazımdır."""
        if self.head is None:
            raise IndexError("boş siyahıdan silmək olmaz")
        if self.head is self.tail:
            return self.pop_front()
        cur = self.head
        while cur.next is not self.tail:
            cur = cur.next
        value = self.tail.value
        cur.next = None
        self.tail = cur
        self._size -= 1
        return value

    def find(self, value):
        """İlk rast gəlinən indeksi qaytarır, yoxdursa -1 - O(n)."""
        idx = 0
        for item in self:
            if item == value:
                return idx
            idx += 1
        return -1

    def remove(self, value):
        """İlk uyğun elementi silir. Silinibsə True - O(n)."""
        prev, cur = None, self.head
        while cur is not None:
            if cur.value == value:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                if cur is self.tail:
                    self.tail = prev
                self._size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def reverse(self):
        """Siyahını yerində tərsinə çevirir - O(n) zaman, O(1) yaddaş."""
        prev, cur = None, self.head
        self.tail = self.head
        while cur is not None:
            nxt = cur.next
            cur.next = prev
            prev, cur = cur, nxt
        self.head = prev

    def is_palindrome(self):
        """Stack ilə palindrom yoxlaması - O(n) zaman, O(n) yaddaş.

        Boş siyahı və tək elementli siyahı palindromdur (True).
        """
        stack = Stack()
        for value in self:
            stack.push(value)
        for value in self:
            if stack.pop() != value:
                return False
        return True


class Stack:
    """LIFO: LinkedList-in başı üzərində qurulub, push/pop O(1)."""

    def __init__(self):
        self._items = LinkedList()

    def __len__(self):
        return len(self._items)

    def is_empty(self):
        return self._items.is_empty()

    def push(self, value):
        self._items.push_front(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("boş stekdən pop")
        return self._items.pop_front()

    def peek(self):
        if self.is_empty():
            raise IndexError("boş stekdə peek")
        return self._items.head.value


class Queue:
    """FIFO: enqueue sona, dequeue əvvəldən - hər ikisi O(1)."""

    def __init__(self):
        self._items = LinkedList()

    def __len__(self):
        return len(self._items)

    def is_empty(self):
        return self._items.is_empty()

    def enqueue(self, value):
        self._items.push_back(value)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("boş növbədən dequeue")
        return self._items.pop_front()

    def front(self):
        if self.is_empty():
            raise IndexError("boş növbədə front")
        return self._items.head.value


def balanced_brackets(text):
    """Mötərizə balansı (Stack tətbiqi): '{[()]}' -> True, '{[(])}' -> False."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for ch in text:
        if ch in "([{":
            stack.push(ch)
        elif ch in pairs:
            if stack.is_empty() or stack.pop() != pairs[ch]:
                return False
    return stack.is_empty()


if __name__ == "__main__":
    ll = LinkedList([1, 2, 3, 2, 1])
    print("Siyahı:", ll, "| palindrom?", ll.is_palindrome())
    ll.reverse()
    print("Tərsinə:", ll)
    print(balanced_brackets("{[()]}"), balanced_brackets("{[(])}"))
