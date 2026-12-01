from collections import defaultdict

parse_line = int

def f1(lst):
    freqs = defaultdict(int)
    for item in lst:
        freqs[item] += 1
    most_common = sorted(freqs, key=freqs.get, reverse=True)[:3]
    return most_common[0] * most_common[1] * most_common[2]

def f2(d):
    pass