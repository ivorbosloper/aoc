import networkx as nx

def parse(s):
    g = nx.Graph()
    for l in s.splitlines():
        node, _ = l.split("-")
        connections = _.split(",")
        g.add_node(node)
        g.add_nodes_from(connections)
        g.add_edges_from((node, c) for c in connections)
    return g

def f1(g):
    # see https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.distance_measures.center.html
    return nx.center(g)[0]

def f2(g):
    if g.number_of_nodes() <10:
        return 0
    corners = [n for n in g.nodes() if g.degree(n) == 2]
    paths = [nx.shortest_path(g, corners[0], n) for n in corners]
    lns = [len(p) for p in paths]
    mx = max(lns)
    mx_index = lns.index(mx)
    if mx_index != 2:
        corners[mx_index], corners[2] = corners[2], corners[mx_index]
        paths[mx_index], paths[2] = paths[2], paths[mx_index]
        lns = [len(p) for p in paths]

    # node[0] -- node[1] == x-axis
    # node[0] -- node[3] == y-axis

    grid = {}
    path_1_2 = nx.shortest_path(g, corners[1], corners[2])
    for y, (start, end) in enumerate(zip(paths[3], path_1_2)):
        for x, node in enumerate(nx.shortest_path(g, start, end)):
            # grid[node] = (x, y)  # this one mixed the x/y mapping on the real input
            grid[node] = (y, x)

    # project from grid to projected space
    # assume projection is (o_x + dx * gx, o_y + dy * gy)
    projected = {
        "1": (47,30),
        "2": (29,59),
        "3": (56,35),
    }

    o_x = o_y = dx = dy = None
    def projection(x, y):
        return o_x + dx * x, o_y + dy * y

    if grid["2"][0] - grid["1"][0] != 0:
        dx = (projected["2"][0] - projected["1"][0]) / (grid["2"][0] - grid["1"][0])

    if grid["2"][1] - grid["1"][1] != 0:
        dy = (projected["2"][1] - projected["1"][1]) / (grid["2"][1] - grid["1"][1])

    assert dx is not None and dy is not None, "Implement point '3' check for lines on a same x or y grid line"

    o_x = projected["1"][0] - (dx * grid["1"][0])
    o_y = projected["1"][1] - (dy * grid["1"][1])

    for n in "123":
        # if this fails, swap the x, y coordinated in `grid[node] = (x, y)`
        assert projection(*grid[n]) == projected[n], f"{projection(*grid[n])} != {projected[n]}"

    return projection(*grid["2026"])
