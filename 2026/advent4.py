def find_pattern(line):
    length = len(line)
    for p_length in range(1, length):
        pattern = list(line[:p_length])
        for j, c2 in enumerate(line[p_length:]):
            if c2 == '?':
                continue
            c = pattern[j % p_length]
            if c != c2:
                if c == "?":
                    pattern[j % p_length] = c2
                    continue
                break
        else:
            return(p_length)
    return length

def f1(lst):
    line = "".join(lst)
    return find_pattern(line)
