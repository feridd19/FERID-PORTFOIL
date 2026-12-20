"""Sintetik söz bazası generatoru (seed ilə təkrarlanabilən, unikal sözlər)."""
import random

from portfolio.hash_or_search import HashTable

CONSONANTS = "bcdfghjklmnprstvyz"
VOWELS = "aeiou"


def generate_words(count=50_000, seed=42, min_len=3, max_len=12):
    """`count` ədəd UNİKAL kiçik hərfli söz (samit/sait növbələşməsi).
    Unikallıq öz HashTable-ımızla yoxlanılır."""
    rng = random.Random(seed)
    seen = HashTable(initial_capacity=count // 2)
    words = []
    while len(words) < count:
        length = rng.randint(min_len, max_len)
        use_consonant = rng.random() < 0.6
        chars = []
        for _ in range(length):
            pool = CONSONANTS if use_consonant else VOWELS
            chars.append(pool[rng.randrange(len(pool))])
            use_consonant = not use_consonant
        word = "".join(chars)
        if seen.put(word, True):
            words.append(word)
    return words


def generate_misses(existing_words, count=20_000, seed=7):
    """Bazada OLMAYAN sözlər (uğursuz axtarış testi üçün)."""
    present = HashTable(initial_capacity=len(existing_words) // 2)
    for w in existing_words:
        present.put(w, True)
    out = []
    for w in generate_words(count * 2, seed=seed):
        if w not in present:
            out.append(w)
            if len(out) == count:
                break
    return out


if __name__ == "__main__":
    sample = generate_words(10)
    print(sample)
