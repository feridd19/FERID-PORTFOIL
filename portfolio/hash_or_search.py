"""
Modul 3 - Axtarış və Heş strukturu (sıfırdan).

* binary_search / lower_bound  - sıralı massivdə
* HashTable                     - Separate Chaining, Horner polinom heşi (a=37),
                                  dinamik resize (λ >= 1.0 -> böyüt, λ < 0.25 -> kiçilt)
Python-un dict/set-indən istifadə olunmur.
"""

_MOD = (1 << 61) - 1      # polinom heşinin tam ədəd böyüməsinin qarşısını alır


def binary_search(arr, target):
    """Sıralı massivdə indeks və ya -1. O(log n), Omega(1)."""
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def lower_bound(arr, target):
    """İlk i ki, arr[i] >= target (yoxdursa len(arr)). O(log n)."""
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def _is_prime(n):
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def next_prime(n):
    """n-dən ƏSAS böyük və ya bərabər ilk sadə ədəd."""
    candidate = max(2, n)
    while not _is_prime(candidate):
        candidate += 1
    return candidate


class _Entry:
    __slots__ = ("key", "value", "next")

    def __init__(self, key, value, nxt=None):
        self.key = key
        self.value = value
        self.next = nxt


class HashTable:
    """Separate Chaining heş cədvəli. Açarlar: str və ya int."""

    MAX_LOAD = 1.0
    MIN_LOAD = 0.25

    def __init__(self, initial_capacity=11):
        self._initial = next_prime(max(3, initial_capacity))
        self._capacity = self._initial
        self._buckets = [None] * self._capacity
        self._size = 0

    # ----------------------------------------------------------- köməkçilər
    @staticmethod
    def _hash(key):
        """Horner qaydası: h = h*37 + ord(c)  (mod 2^61-1)."""
        if isinstance(key, str):
            h = 0
            for ch in key:
                h = (h * 37 + ord(ch)) % _MOD
            return h
        if isinstance(key, int):
            return key % _MOD            # mənfi ədədlər üçün də qeyri-mənfi
        raise TypeError("açar str və ya int olmalıdır")

    def _index(self, key):
        return self._hash(key) % self._capacity

    def __len__(self):
        return self._size

    @property
    def capacity(self):
        return self._capacity

    def load_factor(self):
        return self._size / self._capacity

    def _resize(self, new_capacity):
        old = self._buckets
        self._capacity = new_capacity
        self._buckets = [None] * new_capacity
        for head in old:
            node = head
            while node is not None:
                nxt = node.next                  # düyünü yenidən istifadə edirik
                idx = self._index(node.key)
                node.next = self._buckets[idx]
                self._buckets[idx] = node
                node = nxt

    # ------------------------------------------------------------ əməliyyatlar
    def put(self, key, value):
        """Yeni açar -> True, mövcud açarın yenilənməsi -> False. Orta Θ(1)."""
        idx = self._index(key)
        node = self._buckets[idx]
        while node is not None:
            if node.key == key:
                node.value = value
                return False
            node = node.next
        self._buckets[idx] = _Entry(key, value, self._buckets[idx])
        self._size += 1
        if self.load_factor() >= self.MAX_LOAD:
            self._resize(next_prime(self._capacity * 2 + 1))
        return True

    def get(self, key, default=None):
        node = self._buckets[self._index(key)]
        while node is not None:
            if node.key == key:
                return node.value
            node = node.next
        return default

    def __contains__(self, key):
        node = self._buckets[self._index(key)]
        while node is not None:
            if node.key == key:
                return True
            node = node.next
        return False

    def remove(self, key):
        idx = self._index(key)
        prev, node = None, self._buckets[idx]
        while node is not None:
            if node.key == key:
                if prev is None:
                    self._buckets[idx] = node.next
                else:
                    prev.next = node.next
                self._size -= 1
                if (self._capacity > self._initial
                        and self.load_factor() < self.MIN_LOAD):
                    self._resize(max(self._initial, next_prime(self._capacity // 2)))
                return True
            prev, node = node, node.next
        return False

    def items(self):
        for head in self._buckets:
            node = head
            while node is not None:
                yield node.key, node.value
                node = node.next

    def max_chain_length(self):
        longest = 0
        for head in self._buckets:
            length = 0
            node = head
            while node is not None:
                length += 1
                node = node.next
            if length > longest:
                longest = length
        return longest


if __name__ == "__main__":
    ht = HashTable(initial_capacity=5)
    for i, w in enumerate(["alma", "armud", "heyva", "nar", "uzum", "gilas"]):
        ht.put(w, i)
    print("ölçü:", len(ht), "tutum:", ht.capacity, "λ=%.2f" % ht.load_factor())
    print("armud ->", ht.get("armud"), "| banan ->", ht.get("banan", "yoxdur"))
