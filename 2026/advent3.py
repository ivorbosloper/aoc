def parse(s):
    return [block.split("\n") for block in s.split("\n\n")]

def f1(blocks):
    for block in blocks:
        count = 0
        size = len(block)
        assert size == len(block[0]), block
        for y in range(size-1):
            for x in range(size-1):
                if block[y][x] != "#":
                    continue
                for size in range(1, min(size-y, size-x)):
                    count += block[y][x+size] == "#" and block[y+size][x] == "#" and block[y+size][x+size] == "#"
        print(count)


def f2(blocks):
    for block in blocks:
        count = 0
        size = len(block)
        assert size == len(block[0]), block
        sparse_x_y = [[y for y in range(size-1, -1, -1) if block[y][x] == '#'] for x in range(size)]

        for y in range(size-1):
            for x in range(size-1):
                if block[y][x] != "#":
                    continue
                # for size in range(1, min(size-y, size-x)):
                #     count += block[y][x+size] == "#" and block[y+size][x] == "#" and block[y+size][x+size] == "#"
                for x2 in range(x+1):
                    # pak nu kandidaten uit sparse_x_y[x2] die passen (y2>y, ...)
                    for y2 in sparse_x_y[x2]:
                        if y2 <= y:
                            break
                        # bereken nu x3 en x4
                        xdiff, ydiff = x-x2, y2-y
                        x3, y3 = x + ydiff, y + xdiff
                        x4, y4 = x3 - xdiff, y3 + ydiff
                        try:
                            count += block[y3][x3] == "#" and block[y4][x4] == "#"
                        except IndexError:
                            pass


        print(count)