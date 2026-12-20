# DSA Portfolio & Mini-Case — Elektron Lüğət və Autocomplete (Variant C)

Verilənlərin Strukturu və Alqoritmlər (VSA1) kursu üçün **Fərdi Tətbiqi Portfolio və Mini-Case**.
Dil: **Python 3.x** (yalnız standart kitabxana; `matplotlib` yalnız PNG qrafik üçün ixtiyaridir).

> Qadağa: `sorted()`, `list.sort()`, `heapq`, `bisect`, `dict`/`set` əsaslı axtarış strukturları
> **istifadə olunmur** — bütün struktur və alqoritmlər sıfırdan yazılıb.

## Qovluq strukturu

```
dsa-portfolio-minicase/
├── README.md
├── REPORT.md                   # 5 bölməlik tam hesabat (Word/PDF-ə export oluna bilər)
├── run_demo.py                 # CLI: demo | search | benchmark
├── requirements.txt            # yalnız matplotlib (ixtiyari)
├── portfolio/                  # I Hissə: 4 modul
│   ├── linear_structure.py     #   Singly Linked List, Stack, Queue
│   ├── sorting_recursion.py    #   Insertion / Merge / Quick sort, Hanoy, Fibonacci
│   ├── hash_or_search.py       #   Binary search + Separate Chaining HashTable
│   └── bst_or_graph.py         #   Binary Search Tree (iterativ)
├── mini_case/                  # II Hissə: Variant C
│   ├── structures.py           #   BSTDictionary, HashDictionary, TrieDictionary
│   ├── dataset_generator.py    #   Sintetik unikal söz generatoru (seed ilə)
│   └── benchmark.py            #   Vaxt + yaddaş ölçmə, cədvəl və qrafik
├── tests/
│   └── test_edge_cases.py      # 32 test (unittest)
└── results/
    ├── benchmark_table.md
    └── benchmark_chart.png
```

## Quraşdırma və işə salma

```bash
git clone https://github.com/<istifadəçi-adın>/dsa-portfolio-minicase.git
cd dsa-portfolio-minicase
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt                       # ixtiyari (PNG qrafik)

python run_demo.py demo                               # 4 modulun qısa nümayişi
python run_demo.py search --prefix ba --n 50000       # 3 strukturda autocomplete
python -m unittest discover -s tests -t . -v          # testlər
python -m mini_case.benchmark                         # benchmark (~35-60 saniyə)
```

## Nəticələrin qısa xülasəsi (N = 100 000 söz)

| Struktur | Axtarış (µs) | Autocomplete (µs) | Yaddaş (MB) |
|---|---:|---:|---:|
| BST | 2.86 | 9.3 | 6.4 |
| HashTable | 1.12 | 42 394 | 6.4 |
| Trie | 2.13 | 33.3 | 128.2 |

* **Dəqiq axtarış** üçün HashTable ən sürətlidir.
* **Autocomplete** üçün HashTable yararsızdır (O(n) tarama); BST və Trie işləyir.
* **Yaddaş** baxımından Trie (26-uşaqlı massiv) ~20× bahalıdır.
* Sıralı daxiletmədə BST degenerasiya edir (hündürlük 2000, axtarış ~60× yavaş).

Ətraflı: [`REPORT.md`](REPORT.md). Rəqəmlər Python 3.12.3 mühitində ölçülüb; sənin
maşınında fərqli ola bilər — hesabatı təqdim etməzdən əvvəl benchmark-ı özün işlət.
