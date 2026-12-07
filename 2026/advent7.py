import re
from typing import Optional, Tuple

# "X is at 123,456"
# "Y is -2,+8 from X"
# "Z is between X and Y"

regs = {
    "at": re.compile(r"^(\w+) is at ([+-]?\d+),([+-]?\d+)$"),
    "from": re.compile(r"^(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)$"),
    "between": re.compile(r"^(\w+) is between (\w+) and (\w+)$")
}

class Node:
    _location = None
    graph: dict
    typ: str
    label: str
    labels: Optional[Tuple] = None
    coords: Optional[Tuple[int, int]] = None

    def __init__(self, graph, line):
        self.graph = graph
        for typ, pattern in regs.items():
            if m := pattern.match(line):
                self.typ = typ
                self.label = m.group(1)
                if typ in ("at", "from"):
                    self.coords = (int(m.group(2)), int(m.group(3)))
                    if typ == "from":
                        self.labels = m.group(4),
                    else:
                        self._location = self.coords
                else:
                    self.labels = m.group(2), m.group(3)
                break
        else:
            raise ValueError(f"invalid input {line}")

    @property
    def location(self):
        # print(f"Checking {self.label} ({self.typ})")
        if self._location is None:
            if self.typ == "from":
                node = self.graph[self.labels[0]]
                location = node.location
                self._location = location[0] + self.coords[0], location[1] + self.coords[1]
            else:
                assert self.typ == "between"
                loc1, loc2 = tuple(self.graph[l].location for l in self.labels)
                self._location = (loc1[0] + loc2[0]) / 2, (loc1[1] + loc2[1]) / 2
        # print(f"Found {self.label} -> {self._location}")
        return self._location


def parse(s):
    graph = {}
    graph.update((n.label, n) for n in (Node(graph, line) for line in s.splitlines()))
    return graph

def f1(graph):
    location = graph["SHOVEL"].location
    print(f"{location[0]:.0f},{location[1]:.0f}")
