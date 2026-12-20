"""
Modul 2 - Rekursiv və çeşidləmə alqoritmləri (sıfırdan).

sorted(), list.sort(), heapq, bisect istifadə OLUNMUR.
Üç alqoritm də ixtiyari `key` funksiyasını dəstəkləyir (stabilliyi test etmək üçün).
"""


def _identity(x):
    return x


# ----------------------------------------------------------------- Insertion
def insertion_sort(arr, key=None):
    """Yerində, stabil. O(n^2) pis/orta, Omega(n) (artıq sıralı)."""
    kf = key or _identity
    _insertion_range(arr, 0, len(arr) - 1, kf)
    return arr


def _insertion_range(arr, lo, hi, kf):
    for i in range(lo + 1, hi + 1):
        item = arr[i]
        k = kf(item)
        j = i - 1
        while j >= lo and kf(arr[j]) > k:  # '>' (>= yox) -> stabillik
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = item


# ---------------------------------------------------------------- Merge sort
def merge_sort(arr, key=None):
    """Yeni sıralı siyahı qaytarır. Stabil, Theta(n log n), O(n) əlavə yaddaş."""
    kf = key or _identity
    return _merge_sort(list(arr), kf)


def _merge_sort(arr, kf):
    n = len(arr)
    if n <= 1:
        return arr
    mid = n // 2
    left = _merge_sort(arr[:mid], kf)
    right = _merge_sort(arr[mid:], kf)
    return _merge(left, right, kf)


def _merge(left, right, kf):
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        # '<=' -> bərabər açarlarda sol element əvvəl gəlir (stabillik)
        if kf(left[i]) <= kf(right[j]):
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    while i < len(left):
        out.append(left[i])
        i += 1
    while j < len(right):
        out.append(right[j])
        j += 1
    return out


# ---------------------------------------------------------------- Quick sort
def quick_sort(arr, key=None):
    """Yerində, qeyri-stabil. 3-way partition + median-of-three pivot.

    * Təkrar açarlarda O(n) (hamısı bərabərsə), artıq/tərs sıralı girişdə də
      median-of-three sayəsində O(n log n).
    * Rekursiya yalnız kiçik tərəfə -> dərinlik <= log2(n).
    """
    kf = key or _identity
    _quick(arr, 0, len(arr) - 1, kf)
    return arr


def _median_of_three(arr, lo, hi, kf):
    a, b, c = kf(arr[lo]), kf(arr[(lo + hi) // 2]), kf(arr[hi])
    if a < b:
        if b < c:
            return b
        return c if a < c else a
    if a < c:
        return a
    return c if b < c else b


def _quick(arr, lo, hi, kf):
    while lo < hi:
        if hi - lo < 16:
            _insertion_range(arr, lo, hi, kf)
            return
        pivot = _median_of_three(arr, lo, hi, kf)
        lt, i, gt = lo, lo, hi
        while i <= gt:
            k = kf(arr[i])
            if k < pivot:
                arr[lt], arr[i] = arr[i], arr[lt]
                lt += 1
                i += 1
            elif k > pivot:
                arr[i], arr[gt] = arr[gt], arr[i]
                gt -= 1
            else:
                i += 1
        # [lo, lt-1] < pivot | [lt, gt] == pivot | [gt+1, hi] > pivot
        if lt - lo < hi - gt:
            _quick(arr, lo, lt - 1, kf)
            lo = gt + 1
        else:
            _quick(arr, gt + 1, hi, kf)
            hi = lt - 1


# ------------------------------------------------------- Digər rekursiv nümunələr
def hanoi_moves(n, src="A", aux="B", dst="C"):
    """Hanoy qüllələri: hərəkətlər siyahısı. 2^n - 1 hərəkət -> Theta(2^n)."""
    if n == 0:
        return []
    return (hanoi_moves(n - 1, src, dst, aux)
            + [(src, dst)]
            + hanoi_moves(n - 1, aux, src, dst))


def fib_memo(n):
    """Fibonacci, memoizasiya massivi ilə: Theta(n) (saf rekursiv: Theta(phi^n))."""
    if n < 0:
        raise ValueError("n mənfi ola bilməz")
    memo = [None] * (n + 1)

    def go(k):
        if k <= 1:
            return k
        if memo[k] is None:
            memo[k] = go(k - 1) + go(k - 2)
        return memo[k]

    return go(n)


if __name__ == "__main__":
    data = [5, -2, 0, 9, 5, 1]
    print("merge :", merge_sort(data))
    print("quick :", quick_sort(list(data)))
    print("insert:", insertion_sort(list(data)))
    print("hanoi(3) hərəkət sayı:", len(hanoi_moves(3)))
