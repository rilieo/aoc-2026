from pprint import pprint

def part_1(grid: list[list[str]], m: int, n: int) -> int:
    directions = [(0,1),(1,0),(1,1),(-1,1),(0,-1),(-1,0),(-1,-1),(1,-1)]
    can_be_reached = 0

    for i in range(m):
        for j in range(n):

            if grid[i][j] != "@":
                continue

            rolls = 0
            for x, y in directions:
                new_x, new_y = i + x, j + y

                if 0 <= new_x < m and 0 <= new_y < n and grid[new_x][new_y] == "@":
                    rolls += 1

            if rolls < 4:
                can_be_reached += 1

    return can_be_reached

def part_2(grid: list[list[str]], m: int, n: int) -> int:
    directions = [(0,1),(1,0),(1,1),(-1,1),(0,-1),(-1,0),(-1,-1),(1,-1)]
    removed = 0
    can_be_removed = 1
    to_be_removed = []

    while can_be_removed > 0:
        can_be_removed = 0 
        for i in range(m):
            for j in range(n):

                if grid[i][j] != "@":
                    continue

                rolls = 0
                for x, y in directions:
                    new_x, new_y = i + x, j + y

                    if 0 <= new_x < m and 0 <= new_y < n and grid[new_x][new_y] == "@":
                        rolls += 1

                if rolls < 4:
                    to_be_removed.append((i, j))
                    can_be_removed += 1

        for i, j in to_be_removed:
            grid[i][j] = "."

        removed += can_be_removed

    return removed

with open("input.txt") as data:
    grid = []
    for line in data:
        grid.append(list(line.strip()))

    print(f"part_1={part_1(grid, len(grid), len(grid[0]))}")
    print(f"part_2={part_2(grid, len(grid), len(grid[0]))}")