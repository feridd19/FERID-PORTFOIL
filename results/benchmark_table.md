# Benchmark nəticələri (Variant C: BST vs HashTable vs Trie)

Python 3.12.3, `time.perf_counter`, hər ölçmə üçün ən kiçik dəyər (təkrar=3). Yaddaş: `tracemalloc` (yalnız struktur yükü).

| N | Struktur | Build (s) | Hit (µs) | Miss (µs) | Autocomplete (µs) | Yaddaş (MB) | BST hündürlük |
|---:|---|---:|---:|---:|---:|---:|---:|
| 10,000 | BST | 0.013 | 0.95 | 1.05 | 2.3 | 0.6 | 29 |
| 10,000 | HashTable | 0.021 | 0.79 | 0.76 | 1765.1 | 0.7 | - |
| 10,000 | Trie | 0.076 | 1.53 | 0.57 | 21.5 | 14.6 | - |
| 50,000 | BST | 0.094 | 1.67 | 1.75 | 3.1 | 3.2 | 34 |
| 50,000 | HashTable | 0.114 | 0.93 | 0.96 | 14712.8 | 3.2 | - |
| 50,000 | Trie | 0.719 | 2.91 | 1.26 | 43.2 | 66.4 | - |
| 100,000 | BST | 0.416 | 2.86 | 3.19 | 9.3 | 6.4 | 38 |
| 100,000 | HashTable | 0.395 | 1.12 | 1.09 | 42393.7 | 6.4 | - |
| 100,000 | Trie | 2.303 | 2.13 | 1.27 | 33.3 | 128.2 | - |

## ASCII qrafik (N = 100,000)

**Axtarış (µs)**
```
BST       ██████████████████████████████ 2.86
HashTable ████████████                   1.12
Trie      ██████████████████████         2.13
```
**Autocomplete (µs)**
```
BST       █                              9.26
HashTable ██████████████████████████████ 42393.65
Trie      █                              33.30
```
**Yaddaş (MB)**
```
BST       █                              6.40
HashTable ██                             6.42
Trie      ██████████████████████████████ 128.19
```

## BST degenerasiyası (n = 2,000)

| Daxiletmə sırası | Hündürlük | Orta axtarış (µs) |
|---|---:|---:|
| təsadüfi | 22 | 0.59 |
| sıralı | 2000 | 35.11 |
