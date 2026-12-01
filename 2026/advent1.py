from collections import defaultdict
import math

parse_line = int

def freq_mult(lst, **options):
    freqs = defaultdict(int)
    for item in lst:
        freqs[item] += 1
    return math.prod(sorted(freqs, key=freqs.get, **options)[:3])

def f1(lst):
    return freq_mult(lst, reverse=True)

def f2(lst):
    return freq_mult(lst)
