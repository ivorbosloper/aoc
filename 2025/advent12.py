from dataclasses import dataclass
import math

@dataclass
class Board:
    dimension: tuple[int, int]
    counts: tuple[int, ...]

@dataclass
class Puzzle:
    blocks: list[list[str]]
    boards: list[Board]

    def pixels(self, block):
        return sum(c=='#' for line in self.blocks[block] for c in line)


def parse(input):
    parts = input.split("\n\n")
    blocks = [block.split("\n")[1:] for block in parts[:-1]]
    puzzles = []
    for line in parts[-1].split('\n'):
        p1, p2 = line.split(": ")
        part1 = tuple(map(int, p1.split("x")))
        part2 = tuple(map(int, p2.split()))
        puzzles.append(Board(part1, part2))
    return Puzzle(blocks, puzzles)

def f1(puzzle):
    result = 0
    assert all(len(block) == 3 and len(block[0]) == 3 for block in puzzle.blocks)
    for board in puzzle.boards:
        # 1. reject everything that will never fit
        # Count pixels to be filled with all blocks. Should fit in board space
        required_pixels = sum(count * puzzle.pixels(i) for i, count in enumerate(board.counts))
        if required_pixels > board.dimension[0] * board.dimension[1]:
            # will never fit
            continue

        # 2. accept everything that will fit
        # arrange all 3x3 blocks in rows, without squeezing
        total_blocks = sum(board.counts)
        blocks_x = board.dimension[0] // 3
        if math.ceil(total_blocks / blocks_x * 3) <= board.dimension[1]:
            # will always fit
            result += 1
            continue

        # 3. look at corner cases
        # raise NotImplementedError(board)
        print(f"Failing for {board}")

    return result
