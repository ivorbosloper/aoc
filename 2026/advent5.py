
def getfunc(b):
    assert b[0] == "[" and b[-1] == "]"
    b = b[1:-1]
    if len(b) == 1:
        return lambda x: x * 10 + int(b)
    elif len(b) == 2:
        if b[0] == '*':
            return lambda x: x * int(b[1])
        else:
            return lambda x: x // int(b[1])
    elif b == 'oct':
        return lambda x: int(oct(x)[2:])
    elif b == 'bksp':
        return lambda x: x // 10
    else:
        a, b = b.split("->")
        return lambda x: int(str(x).replace(a, b))

def parse(s):
    buttons = s.split(" ")
    result = []
    for b in buttons:
        result.append(getfunc(b))
    return result

def f1(lst):
    graph = {0: 0}
    for i in range(0, 3):
        for s in [k for k, v in graph.items() if v == i]:
            # print(s)
            for op in lst:
                graph.setdefault(op(s), i+1)
    return sum(graph)


def f2(lst):
    graph = {0: 0}
    for i in range(10000):
        length = len(graph)
        for s in [k for k, v in graph.items() if v == i]:
            # print(s)
            for op in lst:
                val = op(s)
                if val < 10000:
                    graph.setdefault(op(s), i+1)
        if len(graph) == length:
            # no change
            break
    return sum(graph)

