from collections import Counter

order = "roygbv"

def distance(index, c):
    return c - index if c > index else c - index + 6

def parse_line(line):
    return [order.index(c) for c in line]

def calc(line):
    index = count = 0
    for c in line:
        count += distance(index, c)
        index = c
    return count


def f1(lst):
    for line in lst:
        print(calc(line))

def calc2(lst):
    index = count = 0
    counts = dict(Counter(lst))
    while len(counts) > 0:
        high = max(counts, key=lambda c: distance(index, c))
        count += distance(index, high) + 6 * (counts[high]-1)
        # print(index, high, count)
        counts.pop(high)
        index = high
    return count

def f2(lst):
    for line in lst:
        print(calc2(line))
