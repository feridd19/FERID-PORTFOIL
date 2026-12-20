"""
Variant C benchmark: BST vs HashTable vs Trie.

Ölçülənlər (N = 10 000 / 50 000 / 100 000):
  * build vaxtı, uğurlu axtarış (hit), uğursuz axtarış (miss),
    autocomplete (3 hərfli prefiks, limit=10) - orta vaxt (mikrosaniyə)
  * yaddaş: tracemalloc ilə strukturun özünün sərfiyyatı (açar sətirləri və
    dəyərlər əvvəlcədən yaradıldığı üçün YALNIZ struktur yükü ölçülür)
  * bonus: sıralı daxiletmədə BST-nin degenerasiyası

Taymer: time.perf_counter(); hər ölçmə REPEATS dəfə təkrarlanır, ən kiçik dəyər götürülür.
İşə salmaq:  python -m mini_case.benchmark
"""
import os
import random
import sys
import time
import tracemalloc

from mini_case.dataset_generator import generate_misses, generate_words
from mini_case.structures import ALL_STRUCTURES, BSTDictionary
from portfolio.sorting_recursion import merge_sort

SIZES = (10_000, 50_000, 100_000)
HIT_QUERIES = 20_000
MISS_QUERIES = 20_000
PREFIX_QUERIES = 100
REPEATS = 3
RESULTS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results")


def _min_time(fn, repeats):
    best = None
    for _ in range(repeats):
        t0 = time.perf_counter()
        fn()
        dt = time.perf_counter() - t0
        if best is None or dt < best:
            best = dt
    return best


def build(cls, words, values):
    d = cls()
    for w, v in zip(words, values):
        d.add(w, v)
    return d


def measure_memory(cls, words, values):
    tracemalloc.start()
    d = build(cls, words, values)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    del d
    return current, peak


def run(sizes=SIZES, verbose=True):
    max_n = max(sizes)
    all_words = generate_words(max_n, seed=42)
    values = list(range(max_n))
    rng = random.Random(123)
    rows = []
    for n in sizes:
        words, vals = all_words[:n], values[:n]
        hits = [words[rng.randrange(n)] for _ in range(HIT_QUERIES)]
        misses = generate_misses(words, MISS_QUERIES, seed=7)
        prefixes = [words[rng.randrange(n)][:3] for _ in range(PREFIX_QUERIES)]
        for cls in ALL_STRUCTURES:
            build_t = _min_time(lambda: build(cls, words, vals), 1 if n > 50_000 else REPEATS)
            d = build(cls, words, vals)
            hit_t = _min_time(lambda: [d.lookup(w) for w in hits], REPEATS) / HIT_QUERIES
            miss_t = _min_time(lambda: [d.lookup(w) for w in misses], REPEATS) / MISS_QUERIES
            ac_t = _min_time(lambda: [d.autocomplete(p, 10) for p in prefixes], 2) / PREFIX_QUERIES
            cur, peak = measure_memory(cls, words, vals)
            row = {"n": n, "structure": cls.name, "build_s": build_t,
                   "hit_us": hit_t * 1e6, "miss_us": miss_t * 1e6,
                   "autocomplete_us": ac_t * 1e6, "mem_mb": cur / 1e6, "peak_mb": peak / 1e6}
            if cls is BSTDictionary:
                row["height"] = d.height()
            rows.append(row)
            if verbose:
                print(f"N={n:>7} {cls.name:<9} build={build_t:.3f}s hit={row['hit_us']:.2f}us "
                      f"miss={row['miss_us']:.2f}us ac={row['autocomplete_us']:.1f}us "
                      f"mem={row['mem_mb']:.1f}MB", flush=True)
    return rows, all_words


def degenerate_experiment(all_words, n=2_000):
    """Təsadüfi vs sıralı daxiletmədə BST hündürlüyü və axtarış vaxtı."""
    words = all_words[:n]
    sorted_words = merge_sort(words)
    out = {}
    for label, order in (("təsadüfi", words), ("sıralı", sorted_words)):
        d = build(BSTDictionary, order, [0] * n)
        t = _min_time(lambda: [d.lookup(w) for w in words], REPEATS) / n
        out[label] = (d.height(), t * 1e6)
    return n, out


def ascii_bar(value, max_value, width=30):
    return "█" * max(1, int(round(width * value / max_value)))


def write_results(rows, degen):
    os.makedirs(RESULTS_DIR, exist_ok=True)
    lines = ["# Benchmark nəticələri (Variant C: BST vs HashTable vs Trie)", "",
             f"Python {sys.version.split()[0]}, `time.perf_counter`, hər ölçmə üçün ən kiçik dəyər "
             f"(təkrar={REPEATS}). Yaddaş: `tracemalloc` (yalnız struktur yükü).", "",
             "| N | Struktur | Build (s) | Hit (µs) | Miss (µs) | Autocomplete (µs) | Yaddaş (MB) | BST hündürlük |",
             "|---:|---|---:|---:|---:|---:|---:|---:|"]
    for r in rows:
        lines.append(f"| {r['n']:,} | {r['structure']} | {r['build_s']:.3f} | {r['hit_us']:.2f} | "
                     f"{r['miss_us']:.2f} | {r['autocomplete_us']:.1f} | {r['mem_mb']:.1f} | "
                     f"{r.get('height', '-')} |")
    big = max(r["n"] for r in rows)
    lines += ["", f"## ASCII qrafik (N = {big:,})", ""]
    for metric, title in (("hit_us", "Axtarış (µs)"), ("autocomplete_us", "Autocomplete (µs)"),
                          ("mem_mb", "Yaddaş (MB)")):
        sub = [r for r in rows if r["n"] == big]
        mx = max(r[metric] for r in sub)
        lines.append(f"**{title}**")
        lines.append("```")
        for r in sub:
            lines.append(f"{r['structure']:<9} {ascii_bar(r[metric], mx):<30} {r[metric]:.2f}")
        lines.append("```")
    n, out = degen
    lines += ["", f"## BST degenerasiyası (n = {n:,})", "",
              "| Daxiletmə sırası | Hündürlük | Orta axtarış (µs) |", "|---|---:|---:|"]
    for label, (h, t) in out.items():
        lines.append(f"| {label} | {h} | {t:.2f} |")
    path = os.path.join(RESULTS_DIR, "benchmark_table.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    _try_plot(rows)
    return path


def _try_plot(rows):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib yoxdur - yalnız ASCII qrafik yazıldı.")
        return
    sizes = sorted({r["n"] for r in rows})
    names = [c.name for c in ALL_STRUCTURES]
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    for ax, (metric, title) in zip(axes, (("hit_us", "Uğurlu axtarış (µs)"),
                                          ("autocomplete_us", "Autocomplete (µs)"),
                                          ("mem_mb", "Yaddaş (MB)"))):
        for name in names:
            ys = [r[metric] for n in sizes for r in rows if r["n"] == n and r["structure"] == name]
            ax.plot(sizes, ys, marker="o", label=name)
        ax.set_title(title)
        ax.set_xlabel("N")
        ax.set_yscale("log")
        ax.grid(alpha=0.3)
        ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(RESULTS_DIR, "benchmark_chart.png"), dpi=130)


def main():
    rows, words = run()
    degen = degenerate_experiment(words)
    print("Yazıldı:", write_results(rows, degen))


if __name__ == "__main__":
    main()
