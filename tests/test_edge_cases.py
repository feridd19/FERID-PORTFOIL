"""
Unit və edge-case testləri (unittest, əlavə paket tələb olunmur).

İşə salmaq (repozitoriya kökündən):
    python -m unittest discover -s tests -t . -v

Qeyd: testlərdə də sorted()/list.sort() istifadə olunmur - yoxlama
`is_sorted` köməkçisi və Counter (elementlərin itməməsi) ilə aparılır.
"""
import unittest
from collections import Counter

from mini_case.dataset_generator import generate_words
from mini_case.structures import BSTDictionary, HashDictionary, TrieDictionary
from portfolio.bst_or_graph import BST
from portfolio.hash_or_search import HashTable, binary_search, lower_bound, next_prime
from portfolio.linear_structure import LinkedList, Queue, Stack, balanced_brackets
from portfolio.sorting_recursion import (fib_memo, hanoi_moves, insertion_sort,
                                         merge_sort, quick_sort)

SORTS = {"insertion": insertion_sort, "merge": merge_sort, "quick": quick_sort}


def is_sorted(a, key=lambda x: x):
    return all(key(a[i]) <= key(a[i + 1]) for i in range(len(a) - 1))


class TestSortingEdgeCases(unittest.TestCase):
    def check(self, data):
        for name, fn in SORTS.items():
            with self.subTest(algo=name, data=data[:8]):
                out = fn(list(data))
                self.assertTrue(is_sorted(out))
                self.assertEqual(Counter(out), Counter(data))

    def test_1_empty(self):
        self.check([])

    def test_2_single(self):
        self.check([42])

    def test_3_duplicates(self):
        self.check([5, 1, 5, 1, 5, 3, 3, 3, 1] * 10)
        self.check([7] * 200)                       # hamısı bərabər

    def test_4_negative_and_zero(self):
        self.check([0, -1, -100, 0, 5, -5, 0, 100, -100])

    def test_5_already_sorted(self):
        self.check(list(range(2000)))

    def test_6_reverse_sorted(self):
        self.check(list(range(2000, 0, -1)))

    def test_stability(self):
        data = [(1, "a"), (0, "b"), (1, "c"), (0, "d"), (1, "e")] * 20
        for fn in (insertion_sort, merge_sort):
            out = fn(list(data), key=lambda p: p[0])
            self.assertTrue(is_sorted(out, key=lambda p: p[0]))
            for k in (0, 1):                       # eyni açarlarda ilkin sıra qorunur
                self.assertEqual([p for p in out if p[0] == k],
                                 [p for p in data if p[0] == k])

    def test_large_sorted_no_recursion_error(self):
        data = list(range(50_000))
        self.assertTrue(is_sorted(quick_sort(list(data))))
        self.assertTrue(is_sorted(quick_sort(data[::-1])))

    def test_recursion_helpers(self):
        self.assertEqual(len(hanoi_moves(5)), 31)
        self.assertEqual(hanoi_moves(0), [])
        self.assertEqual(fib_memo(30), 832040)
        with self.assertRaises(ValueError):
            fib_memo(-1)


class TestLinear(unittest.TestCase):
    def test_empty_list_ops(self):
        ll = LinkedList()
        self.assertEqual(len(ll), 0)
        self.assertEqual(ll.find(1), -1)
        self.assertFalse(ll.remove(1))
        self.assertTrue(ll.is_palindrome())
        with self.assertRaises(IndexError):
            ll.pop_front()
        with self.assertRaises(IndexError):
            ll.pop_back()

    def test_single_element(self):
        ll = LinkedList([9])
        self.assertTrue(ll.is_palindrome())
        ll.reverse()
        self.assertEqual(list(ll), [9])
        self.assertEqual(ll.pop_back(), 9)
        self.assertIsNone(ll.head)
        self.assertIsNone(ll.tail)

    def test_duplicates_negative_zero(self):
        ll = LinkedList([0, -1, 0, -1, 0])
        self.assertEqual(ll.find(-1), 1)
        self.assertTrue(ll.remove(0))               # yalnız ilk 0 silinir
        self.assertEqual(list(ll), [-1, 0, -1, 0])

    def test_tail_maintained(self):
        ll = LinkedList([1, 2, 3])
        ll.remove(3)
        ll.push_back(4)
        self.assertEqual(list(ll), [1, 2, 4])
        ll.reverse()
        ll.push_back(0)
        self.assertEqual(list(ll), [4, 2, 1, 0])

    def test_palindrome(self):
        self.assertTrue(LinkedList([1, 2, 3, 2, 1]).is_palindrome())
        self.assertFalse(LinkedList([1, 2, 3]).is_palindrome())

    def test_stack_queue(self):
        s, q = Stack(), Queue()
        for x in (4, 7):
            s.push(x)
            q.enqueue(x)
        self.assertEqual((s.pop(), q.dequeue()), (7, 4))
        self.assertEqual((s.peek(), q.front()), (4, 7))
        s.pop(); q.dequeue()
        with self.assertRaises(IndexError):
            s.pop()
        with self.assertRaises(IndexError):
            q.dequeue()

    def test_brackets(self):
        self.assertTrue(balanced_brackets("{[()]}"))
        self.assertFalse(balanced_brackets("{[(])}"))
        self.assertTrue(balanced_brackets(""))
        self.assertFalse(balanced_brackets("("))


class TestSearchAndHash(unittest.TestCase):
    def test_binary_search(self):
        self.assertEqual(binary_search([], 1), -1)
        self.assertEqual(binary_search([5], 5), 0)
        arr = [-10, -3, 0, 0, 4, 9]
        self.assertEqual(binary_search(arr, 4), 4)
        self.assertEqual(binary_search(arr, 7), -1)
        self.assertEqual(lower_bound(arr, 0), 2)
        self.assertEqual(lower_bound(arr, 100), 6)

    def test_hash_empty_single(self):
        ht = HashTable()
        self.assertEqual(len(ht), 0)
        self.assertIsNone(ht.get("x"))
        self.assertFalse(ht.remove("x"))
        ht.put("x", 1)
        self.assertIn("x", ht)

    def test_hash_duplicate_keys_update(self):
        ht = HashTable()
        self.assertTrue(ht.put("a", 1))
        self.assertFalse(ht.put("a", 2))
        self.assertEqual((len(ht), ht.get("a")), (1, 2))

    def test_hash_negative_zero_int_keys(self):
        ht = HashTable()
        for k in (-5, 0, 5, -1):
            ht.put(k, k * 10)
        self.assertEqual([ht.get(k) for k in (-5, 0, 5, -1)], [-50, 0, 50, -10])
        with self.assertRaises(TypeError):
            ht.put(1.5, 0)

    def test_hash_resize_grow_shrink(self):
        ht = HashTable(initial_capacity=5)
        start = ht.capacity
        for i in range(500):
            ht.put(i, i)
        self.assertGreater(ht.capacity, start)
        self.assertLess(ht.load_factor(), 1.0)
        for i in range(495):
            self.assertTrue(ht.remove(i))
        self.assertLess(ht.capacity, 500)
        self.assertEqual([ht.get(i) for i in range(495, 500)], list(range(495, 500)))

    def test_next_prime(self):
        self.assertEqual([next_prime(n) for n in (0, 2, 8, 14)], [2, 2, 11, 17])


class TestBST(unittest.TestCase):
    def test_empty(self):
        t = BST()
        self.assertEqual((len(t), t.height()), (0, 0))
        self.assertIsNone(t.search(1))
        self.assertFalse(t.delete(1))
        with self.assertRaises(ValueError):
            t.min_key()
        self.assertEqual(list(t.inorder()), [])

    def test_single_and_duplicates(self):
        t = BST()
        self.assertTrue(t.insert(5, "a"))
        self.assertFalse(t.insert(5, "b"))
        self.assertEqual((len(t), t.search(5), t.height()), (1, "b", 1))
        self.assertTrue(t.delete(5))
        self.assertIsNone(t.root)

    def test_negative_zero_and_delete_cases(self):
        t = BST()
        for k in (0, -10, 10, -20, -5, 5, 20):
            t.insert(k)
        self.assertEqual([k for k, _ in t.inorder()], [-20, -10, -5, 0, 5, 10, 20])
        t.delete(-20)                                # yarpaq
        t.delete(10)                                 # 2 uşaq
        t.delete(0)                                  # kök, 2 uşaq
        keys = [k for k, _ in t.inorder()]
        self.assertTrue(is_sorted(keys))
        self.assertEqual(Counter(keys), Counter([-10, -5, 5, 20]))
        self.assertEqual((t.min_key(), t.max_key()), (-10, 20))

    def test_sorted_and_reverse_insert_degenerate(self):
        for order in (range(5000), range(5000, 0, -1)):
            t = BST()
            for k in order:
                t.insert(k)
            self.assertEqual(t.height(), 5000)       # RecursionError olmur (iterativ)
            self.assertTrue(is_sorted([k for k, _ in t.inorder()]))


class TestMiniCaseDictionaries(unittest.TestCase):
    WORDS = ["bal", "balaca", "balina", "bat", "kitab", "kitabxana", "kot"]

    def build(self, cls, words):
        d = cls()
        for i, w in enumerate(words):
            d.add(w, i)
        return d

    def test_all_structures_agree(self):
        for cls in (BSTDictionary, HashDictionary, TrieDictionary):
            with self.subTest(cls=cls.name):
                d = self.build(cls, self.WORDS)
                self.assertEqual(d.lookup("kitab"), 4)
                self.assertIsNone(d.lookup("kitabx"))
                self.assertEqual(d.autocomplete("ba"),
                                 ["bal", "balaca", "balina", "bat"])
                self.assertEqual(d.autocomplete("ba", limit=2), ["bal", "balaca"])
                self.assertEqual(d.autocomplete("zz"), [])

    def test_empty_structures(self):
        for cls in (BSTDictionary, HashDictionary, TrieDictionary):
            d = cls()
            self.assertIsNone(d.lookup("a"))
            self.assertEqual(d.autocomplete("a"), [])

    def test_duplicate_words(self):
        for cls in (BSTDictionary, HashDictionary, TrieDictionary):
            d = self.build(cls, ["a", "a", "a"])
            self.assertFalse(d.add("a", 9))
            self.assertEqual(d.lookup("a"), 9)

    def test_trie_rejects_invalid(self):
        t = TrieDictionary()
        with self.assertRaises(ValueError):
            t.add("Alma")
        with self.assertRaises(ValueError):
            t.add("")
        self.assertIsNone(t.lookup("a1"))

    def test_random_agreement_on_generated_words(self):
        words = generate_words(3000, seed=1)
        ds = [self.build(c, words) for c in (BSTDictionary, HashDictionary, TrieDictionary)]
        for prefix in ("ba", "ko", "x", "zeb"):
            res = [d.autocomplete(prefix, 15) for d in ds]
            self.assertEqual(res[0], res[1])
            self.assertEqual(res[1], res[2])

    def test_generator_unique_and_reproducible(self):
        a, b = generate_words(2000, seed=5), generate_words(2000, seed=5)
        self.assertEqual(a, b)
        self.assertEqual(len(Counter(a)), 2000)


if __name__ == "__main__":
    unittest.main()
