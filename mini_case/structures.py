"""
Variant C - Elektron Lüğət & Autocomplete: üç struktur eyni interfeysdə.

    add(word, value)            lookup(word) -> value | None
    autocomplete(prefix, limit) -> əlifba sırası ilə ilk `limit` söz

BSTDictionary   : BST (portfolio/bst_or_graph.py)
HashDictionary  : Separate Chaining HashTable (portfolio/hash_or_search.py)
TrieDictionary  : 26-uşaqlı Trie (yalnız a-z)
"""
from portfolio.bst_or_graph import BST
from portfolio.hash_or_search import HashTable
from portfolio.sorting_recursion import merge_sort


class BSTDictionary:
    name = "BST"

    def __init__(self):
        self._tree = BST()

    def add(self, word, value=None):
        return self._tree.insert(word, value)

    def lookup(self, word):
        return self._tree.search(word)

    def height(self):
        return self._tree.height()

    def autocomplete(self, prefix, limit=10):
        """lower_bound(prefix)-dən başlayıb in-order gəzirik. Prefiksli sözlər
        əlifba sırasında ardıcıldır -> ilk uyğunsuzluqda dayanırıq."""
        result = []
        for word, _ in self._tree.items_from(prefix):
            if not word.startswith(prefix) or len(result) >= limit:
                break
            result.append(word)
        return result


class HashDictionary:
    name = "HashTable"

    def __init__(self):
        self._table = HashTable()

    def add(self, word, value=None):
        return self._table.put(word, value)

    def lookup(self, word):
        return self._table.get(word)

    def autocomplete(self, prefix, limit=10):
        """Heş cədvəli sıranı saxlamır -> bütün cədvəli tarama O(n) + uyğun
        gələnlərin (m ədəd) merge_sort ilə sıralanması O(m log m)."""
        matches = [w for w, _ in self._table.items() if w.startswith(prefix)]
        return merge_sort(matches)[:limit]


class _TrieNode:
    __slots__ = ("children", "is_word", "value")

    def __init__(self):
        self.children = [None] * 26
        self.is_word = False
        self.value = None


def _check_word(word):
    if not word:
        raise ValueError("boş söz əlavə etmək olmaz")
    for ch in word:
        if not ("a" <= ch <= "z"):
            raise ValueError("Trie yalnız kiçik latın hərflərini (a-z) qəbul edir")


class TrieDictionary:
    name = "Trie"

    def __init__(self):
        self._root = _TrieNode()
        self._size = 0
        self.node_count = 1

    def __len__(self):
        return self._size

    def add(self, word, value=None):
        _check_word(word)
        node = self._root
        for ch in word:
            i = ord(ch) - 97
            nxt = node.children[i]
            if nxt is None:
                nxt = node.children[i] = _TrieNode()
                self.node_count += 1
            node = nxt
        is_new = not node.is_word
        node.is_word = True
        node.value = value
        if is_new:
            self._size += 1
        return is_new

    def _walk(self, text):
        node = self._root
        for ch in text:
            if not ("a" <= ch <= "z"):
                return None
            node = node.children[ord(ch) - 97]
            if node is None:
                return None
        return node

    def lookup(self, word):
        node = self._walk(word)
        return node.value if node is not None and node.is_word else None

    def autocomplete(self, prefix, limit=10):
        """Prefiks düyününə qədər O(L), sonra iterativ DFS (uşaqlar a->z sırası
        ilə) - `limit` söz tapılan kimi dayanır."""
        start = self._walk(prefix)
        if start is None:
            return []
        result = []
        stack = [(start, prefix)]
        while stack and len(result) < limit:
            node, text = stack.pop()
            if node.is_word:
                result.append(text)
            for i in range(25, -1, -1):          # tərsinə push -> 'a' ilk çıxır
                child = node.children[i]
                if child is not None:
                    stack.append((child, text + chr(97 + i)))
        return result


ALL_STRUCTURES = (BSTDictionary, HashDictionary, TrieDictionary)
