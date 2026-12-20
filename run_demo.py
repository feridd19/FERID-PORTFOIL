"""CLI: python run_demo.py [demo | search --prefix abc | benchmark]"""
import argparse

from mini_case.dataset_generator import generate_words
from mini_case.structures import BSTDictionary, HashDictionary, TrieDictionary
from portfolio.bst_or_graph import BST
from portfolio.hash_or_search import HashTable, binary_search
from portfolio.linear_structure import LinkedList, Queue, balanced_brackets
from portfolio.sorting_recursion import merge_sort, quick_sort


def demo():
    print("== 1. Linear ==")
    ll = LinkedList([1, 2, 3, 2, 1])
    print(ll, "| palindrom:", ll.is_palindrome(), "|", balanced_brackets("{[()]}"))
    q = Queue()
    q.enqueue("A"); q.enqueue("B")
    print("Queue dequeue:", q.dequeue())
    print("== 2. Sorting ==")
    data = [5, -2, 0, 9, 5, 1]
    print(merge_sort(data), quick_sort(list(data)))
    print("== 3. Search/Hash ==")
    print("binary_search:", binary_search(merge_sort(data), 9))
    ht = HashTable(); ht.put("alma", 1)
    print("hash get:", ht.get("alma"))
    print("== 4. BST ==")
    t = BST()
    for k in (50, 30, 70, 20, 40):
        t.insert(k)
    print([k for k, _ in t.inorder()], "hündürlük", t.height())


def search(prefix, n):
    words = generate_words(n)
    for cls in (BSTDictionary, HashDictionary, TrieDictionary):
        d = cls()
        for i, w in enumerate(words):
            d.add(w, i)
        print(f"{cls.name:<9}", d.autocomplete(prefix, 10))


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("demo")
    s = sub.add_parser("search")
    s.add_argument("--prefix", default="ba")
    s.add_argument("--n", type=int, default=50_000)
    sub.add_parser("benchmark")
    args = p.parse_args()
    if args.cmd == "search":
        search(args.prefix, args.n)
    elif args.cmd == "benchmark":
        from mini_case import benchmark
        benchmark.main()
    else:
        demo()


if __name__ == "__main__":
    main()
