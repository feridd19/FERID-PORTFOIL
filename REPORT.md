# Mini-Case Hesabatı — Elektron Lüğət və Autocomplete (Variant C)

**Kurs:** Verilənlərin Strukturu və Alqoritmlər • **Dil:** Python 3.12 • **Baza:** 10 000 / 50 000 / 100 000 sintetik söz

---

## 1. Problem Analizi və Struktur Seçimi

**Problem.** Elektron lüğət iki əməliyyatı dəstəkləməlidir: (a) sözün dəqiq axtarışı, (b) prefiks üzrə autocomplete (əlifba sırası ilə ilk 10 təklif). Bu iki tələb müxtəlif strukturları üstün edir.

| Struktur | Dəqiq axtarış | Autocomplete | Yaddaş | Əsas üstünlük / çatışmazlıq |
|---|---|---|---|---|
| **BST** | orta Θ(log n), pis O(n) | Θ(log n + k) | az (1 düyün/söz) | Sıranı saxlayır; sıralı daxiletmədə degenerasiya edir |
| **Hash Table (chaining)** | orta Θ(1), pis O(n) | Θ(n + m log m) | az | Ən sürətli dəqiq axtarış; sıra yoxdur → prefiks üçün bütün cədvəl taranır |
| **Trie** | Θ(L) (L = söz uzunluğu) | Θ(L + k·L) | çox (26 göstərici/düyün) | n-dən asılı olmayan vaxt; yaddaş bahalıdır |

**Time–space trade-off.** Trie yaddaşı vaxta dəyişir: hər düyündə 26 yerlik massiv saxlayır (yaddaş israfı), qarşılığında axtarış sözün uzunluğundan asılı olur və prefiks düyününə birbaşa çatır. Hash Table yaddaşa qənaət edir və dəqiq axtarışda ən sürətlidir, amma açarların əlifba düzümünü itirir — autocomplete üçün bu çox böyük cəzadır. BST ikisinin ortasıdır: yaddaş az, prefiks axtarışı mümkün (lower_bound + in-order), lakin balanslaşdırılmamış olduğu üçün giriş sırasından asılıdır.

**Qərar.** Dəqiq axtarış üstünlük təşkil edirsə → **HashTable**; autocomplete əsas funksiyadırsa və yaddaş məhdud deyilsə → **Trie**; yaddaş məhduddursa və autocomplete lazımdırsa → **BST** (praktikada balanslaşdırılmış variant, məs. AVL). Bu layihədə üçü də reallaşdırılıb və ölçülüb.

---

## 2. Mənbə Kodu və Sənədləşdirmə

Bütün modullar docstring ilə sənədləşdirilib; hər fayl `python <fayl>.py` ilə öz mini-demosunu işlədir.

| Fayl | Məzmun |
|---|---|
| `portfolio/linear_structure.py` | `LinkedList` (head+tail), `Stack`, `Queue`, `balanced_brackets`, `is_palindrome` |
| `portfolio/sorting_recursion.py` | `insertion_sort`, `merge_sort` (stabil), `quick_sort` (3-way + median-of-three), `hanoi_moves`, `fib_memo` |
| `portfolio/hash_or_search.py` | `binary_search`, `lower_bound`, `HashTable` (Horner a=37, λ≥1.0 böyüt, λ<0.25 kiçilt) |
| `portfolio/bst_or_graph.py` | `BST` — iterativ insert/search/delete/height/in-order/`items_from` |
| `mini_case/structures.py` | `BSTDictionary`, `HashDictionary`, `TrieDictionary` (eyni interfeys) |
| `mini_case/dataset_generator.py` | seed-ə görə təkrarlanabilən unikal söz generatoru |
| `mini_case/benchmark.py` | `perf_counter` + `tracemalloc` ölçmələri, cədvəl və qrafik |
| `run_demo.py` | CLI (`demo`, `search`, `benchmark`) |

**Dizayn qərarları.** (1) BST bütün əməliyyatlarda iterativdir — sıralı daxiletmədə rekursiya `RecursionError` verərdi. (2) Quick Sort-da yalnız kiçik tərəfə rekursiya edilir, böyük tərəf dövrlə işlənir → dərinlik ≤ log₂n. (3) Heş funksiyası `h = h·37 + ord(c) (mod 2⁶¹−1)` — ədəd böyüməsi olmur.

---

## 3. Test Halları (Unit & Edge Cases)

Fayl: `tests/test_edge_cases.py` — **32 test, hamısı keçir** (`python -m unittest discover -s tests -t . -v`).

| # | Ssenari | Harada yoxlanılır |
|---|---|---|
| 1 | Boş struktur | sıralamalar, LinkedList, HashTable, BST, 3 lüğət |
| 2 | Tək element | sıralamalar, LinkedList (`pop_back` sonrası head/tail = None), BST |
| 3 | Təkrar açarlar | sıralamalar (hamısı bərabər), HashTable/BST yenilənməsi, lüğətlər, stabillik testi |
| 4 | Mənfi / sıfır dəyərlər | sıralamalar, `HashTable` int açarları, BST silmə halları |
| 5 | Artıq sıralanmış | sıralamalar (2000 və 50 000 element), BST (hündürlük = 5000) |
| 6 | Tərs sıralanmış | sıralamalar, BST, `quick_sort` 50 000 elementdə |
| + | Resize böyüt/kiçilt, prefiks nəticələrinin 3 strukturda eyni olması, Trie-nin yanlış simvolları rədd etməsi, generator təkrarlanabilirliyi | — |

---

## 4. Nəzəri və Empirik Performans Analizi

### 4.1 Nəzəri mürəkkəblik (n = element sayı, L = söz uzunluğu, k = təklif sayı, m = prefiksə uyğun söz sayı)

| Əməliyyat | O (pis) | Ω (yaxşı) | Θ (orta / dəqiq) |
|---|---|---|---|
| LinkedList `push_front`, `push_back`, `pop_front` | O(1) | Ω(1) | Θ(1) |
| LinkedList `pop_back`, `find`, `remove` | O(n) | Ω(1) | — (halından asılı) |
| Stack / Queue əməliyyatları | O(1) | Ω(1) | Θ(1) |
| Insertion Sort | O(n²) | Ω(n) | — (Θ yoxdur) |
| Merge Sort | O(n log n) | Ω(n log n) | **Θ(n log n)**, yaddaş Θ(n) |
| Quick Sort (3-way, median-of-3) | O(n²) (xüsusi qurulmuş giriş) | Ω(n) (hamısı bərabər) | Θ(n log n) orta |
| `binary_search` | O(log n) | Ω(1) | Θ(log n) |
| HashTable `put/get/remove` | O(n) (hamısı bir zəncirdə) | Ω(1) | Θ(1) orta; `put` amortizə Θ(1) |
| BST `insert/search/delete` | O(n) (degenerasiya) | Ω(1) | Θ(log n) (təsadüfi giriş) |
| BST autocomplete | O(n) | Ω(log n) | Θ(log n + k) |
| Trie `add/lookup` | O(L) | Ω(1) (uğursuz, ilk simvol) | Θ(L) |
| Trie autocomplete | O(L + k·L) | Ω(L) | Θ(L + k·L) |
| Hash autocomplete | O(n + m log m) | Ω(n) | Θ(n + m log m) |

### 4.2 Empirik ölçmələr

Metod: `time.perf_counter()`, hər ölçmə 3 dəfə təkrarlanıb və ən kiçik dəyər götürülüb; yaddaş `tracemalloc` ilə (açar sətirləri və dəyərlər əvvəlcədən yaradıldığı üçün **yalnız strukturun özünün yükü** ölçülür). 20 000 uğurlu + 20 000 uğursuz axtarış, 100 prefiks sorğusu (3 hərf, limit=10). Mühit: Python 3.12.3.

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

![Benchmark qrafiki](results/benchmark_chart.png)

**BST degenerasiyası (n = 2 000):** təsadüfi daxiletmə → hündürlük 22, axtarış 0.59 µs; sıralı daxiletmə → hündürlük 2000, axtarış 35.11 µs (~60× yavaş).

### 4.3 Şərh

* **Dəqiq axtarış.** HashTable ən sürətlidir və N böyüdükcə demək olar ki, sabit qalır (0.79 → 1.12 µs), nəzəri Θ(1) ilə uyğundur. BST 0.95 → 2.86 µs-ə qədər artır — Θ(log n) və hündürlüyün 29 → 38 böyüməsi ilə uyğundur.
* **Autocomplete.** HashTable-da N ilə təxminən xətti artır (1.8 ms → 14.7 ms → 42.4 ms) — hər sorğuda bütün cədvəl taranır. BST (2–9 µs) və Trie (21–43 µs) N-dən praktiki olaraq asılı deyil; Trie-nin Python-da BST-dən yavaş görünməsi 26 uşaq üzərində dövr və sətir birləşdirməsinin sabit əmsalından irəli gəlir.
* **Yaddaş.** BST və HashTable demək olar ki, eynidir (~64 bayt/söz). Trie ~1.3 KB/söz sərf edir — hər düyündə 26 yerlik siyahı saxlanılır.
* **Triе-nin N=100 000-də N=50 000-dən "daha sürətli" görünməsi** ölçmə küyüdür (keş və prefiks paylanması; ilk 3 hərfə düşən söz sayı dəyişir). Fərqlər 2× daxilindədir, ona görə nəticə kimi yox, xəbərdarlıq kimi qeyd olunur: mikrosaniyə səviyyəli ölçmələr maşından və yükdən asılıdır.

---

## 5. Texniki Refleksiya və AI Şəffaflıq Bəyanatı

### 5.1 Əsas məhdudiyyətlər və N > 10⁷ üçün plan

**Məhdudiyyətlər.**
1. **BST balanslaşdırılmayıb** — sıralı giriş O(n) hündürlük verir (testdə və benchmark-da göstərilib).
2. **Trie yaddaşı** — 26-yerlik massivlər 100 000 sözdə ~128 MB tutur; 10⁷ söz üçün ~12 GB olardı.
3. **HashDictionary.autocomplete O(n)** — prefiks sorğusu üçün struktur uyğun deyil.
4. **Trie yalnız `a–z`** — Azərbaycan hərfləri (ə, ö, ş...) dəstəklənmir.
5. **Python sabit əmsalları** — ölçmələr mikrosaniyə səviyyəsindədir, maşından asılıdır; `tracemalloc` yalnız Python obyektlərini sayır.
6. `quick_sort` stabil deyil, `merge_sort` hər səviyyədə kəsik (`arr[:mid]`) ilə əlavə yaddaş yaradır.

**N > 10⁷ optimallaşdırma planı.**
* BST → **AVL/Red-Black** (hündürlük ≤ ~1.44 log n) və ya yaddaş-dostu **sıralı massiv + `lower_bound`** (autocomplete Θ(log n + k), düyün başlığı yoxdur).
* Trie → **sıxılmış Trie (Radix/Patricia)** və ya **DAWG**; uşaqlar üçün massiv əvəzinə kiçik sıralı cüt-siyahı; dəyərlər üçün int massivlər (C++/NumPy tipli yaddaş).
* HashTable → **open addressing** bitişik massivdə (keş lokallığı), yalnız dəqiq axtarış üçün; autocomplete üçün ayrıca sıralı indeks.
* Sıralama → **bottom-up Merge Sort** bir köməkçi buferlə (kəsik yoxdur); verilənlər RAM-a sığmırsa **xarici (external) merge sort**.
* Sorğu yükü → ən çox işlənən prefikslər üçün **keş**, bazanın **parçalara (sharding)** bölünməsi.

### 5.2 AI istifadəsi — mərhələ və prompt qeydi

> ⚠️ **Təqdim etməzdən əvvəl bu bölməni öz real istifadənə uyğun düzəlt.** Aşağıdakı qeyd bu layihənin hazırlanma prosesini əks etdirir; kurs qaydalarına görə AI istifadəsi dəqiq göstərilməlidir.

| Mərhələ | Alət | Məqsəd | Prompt (qısa məzmun) |
|---|---|---|---|
| 1. Layihə planı və kod generasiyası | Claude (Anthropic) | Variant C seçimi, 4 modul, mini-case strukturları, test və benchmark skriptləri | «Senior mentor kimi, qaydalara uyğun (hazır sıralama/heap/axtarış kitabxanası olmadan), GitHub-a hazır, 5 bölməli portfolio layihəsi hazırla» |
| 2. İcra və doğrulama | Claude-un kod icrası mühiti | Testlərin və benchmark-ın işə salınması, nəticələrin cədvələ köçürülməsi | — |
| 3. Mənim işim | — | *(doldur: kodu oxudum, sətir-sətir başa düşdüm, nə dəyişdim, öz maşınımda benchmark-ı yenidən işlətdim və s.)* | — |

### 5.3 Şifahi müdafiə üçün "Cheat Sheet" — 2 əsas funksiya

#### A) `HashTable.put(key, value)` — `portfolio/hash_or_search.py`

```python
def put(self, key, value):
    idx = self._index(key)                      # 1
    node = self._buckets[idx]                   # 2
    while node is not None:                     # 3
        if node.key == key:                     # 4
            node.value = value                  # 5
            return False                        # 6
        node = node.next                        # 7
    self._buckets[idx] = _Entry(key, value, self._buckets[idx])   # 8
    self._size += 1                             # 9
    if self.load_factor() >= self.MAX_LOAD:     # 10
        self._resize(next_prime(self._capacity * 2 + 1))          # 11
    return True                                 # 12
```

1. Açar Horner heşi ilə tam ədədə çevrilir, `mod capacity` ilə səbət indeksi alınır.
2. Həmin səbətin zəncirinin ilk düyünü götürülür (boşdursa `None`).
3–7. Zənciri gəzirik; eyni açar tapılsa dəyər **yenilənir** və `False` qaytarılır (təkrar açar yaranmır).
8. Açar tapılmadısa yeni düyün zəncirin **başına** qoşulur — O(1), tail axtarmaq lazım deyil.
9. Element sayı artır.
10–11. Yük faktoru λ = size / capacity ≥ 1.0 olarsa tutum 2× böyüdülür (növbəti sadə ədəd); `_resize` mövcud düyünləri yeni indekslərə **yenidən bağlayır**. Bu O(n)-dir, lakin nadir baş verdiyi üçün `put` **amortizə O(1)**-dir.
12. Yeni açar əlavə olunub → `True`.

**Çox soruşulan suallar:** Niyə sadə ədəd? — bölmə qalıqlarının bərabər paylanması üçün. Pis hal? — bütün açarlar bir səbətə düşsə O(n). Silmədə nə olur? — λ < 0.25 olduqda tutum yarıya enir.

#### B) `TrieDictionary.autocomplete(prefix, limit)` — `mini_case/structures.py`

```python
def autocomplete(self, prefix, limit=10):
    start = self._walk(prefix)                          # 1
    if start is None:                                   # 2
        return []
    result = []                                         # 3
    stack = [(start, prefix)]                           # 4
    while stack and len(result) < limit:                # 5
        node, text = stack.pop()                        # 6
        if node.is_word:                                # 7
            result.append(text)
        for i in range(25, -1, -1):                     # 8
            child = node.children[i]
            if child is not None:
                stack.append((child, text + chr(97 + i)))   # 9
    return result                                       # 10
```

1–2. `_walk` prefiksin hər hərfi üçün uşağa enir — O(L). Yol yoxdursa heç bir söz bu prefiksdə başlamır → boş siyahı.
3–4. Nəticə siyahısı və **açıq stek** (rekursiya əvəzinə); başlanğıcda prefiks düyünü və onun mətni.
5. Stek boşalana və ya `limit` qədər söz tapılana qədər davam edirik — **erkən dayanma** autocomplete-i sürətli edir.
6. Stekdən düyün götürülür (DFS).
7. Düyün söz sonudursa, onun mətni nəticəyə əlavə olunur (prefiksin özü də söz ola bilər).
8. Uşaqlar **z-dən a-ya** stekə qoyulur; stek LIFO olduğu üçün `a` birinci çıxır → nəticə **əlifba sırasındadır** (sıralama alqoritmi lazım deyil).
9. Uşağın mətni = valideynin mətni + uyğun hərf (`chr(97 + i)`).
10. Nəticə qaytarılır.

**Çox soruşulan suallar:** Mürəkkəblik? — prefiksə enmək O(L), sonra yalnız tapılan k söz üçün lazım olan düyünlər. Niyə yaddaş bahadır? — hər düyündə 26 yerlik siyahı. Niyə iterativ? — uzun sözlərdə rekursiya dərinliyi riskindən qaçmaq üçün.

---

## Mənbələr
1. M. A. Weiss — *Data Structures and Algorithm Analysis in C++*, Fəsil 4 (Trees), Fəsil 5 (Hashing).
2. M. T. Goodrich, R. Tamassia, M. H. Goldwasser — *Data Structures and Algorithms in Python*, Fəsil 10 (Maps, Hash Tables), Fəsil 11 (Search Trees), Fəsil 13 (Text Processing: Tries).
