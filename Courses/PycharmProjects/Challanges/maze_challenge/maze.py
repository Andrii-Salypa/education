def start_found(maze):
    for i in maze:
        if "S" in i:
            row = maze.index(i)
            column = maze[row].index("S")
            return (row, column)


def cand_update(current_pos, hint):
    x, y = current_pos
    candidates = {
        "up": (x - 1, y),
        "down": (x + 1, y),
        "left": (x, y - 1),
        "right": (x, y + 1),
    }
    return candidates[hint]

def is_valid(x, y, maze):
    return 0 <= x < len(maze) and 0 <= y < len(maze[0]) and maze[x][y] != "X"

def get_all_dirs(x, y, hint_dirs):
    all_directions = []

    if (x, y) in hints:
        all_directions.append(hints[(x, y)])

    for direction in hint_dirs:
        if direction not in all_directions:
            all_directions.append(direction)

    return all_directions

def find_path(maze, hints):
    start = start_found(maze)
    visited = []
    curr_map = [(start, [start])]  # позиція, шлях

    hint_dirs = ["up", "down", "left", "right"]

    while curr_map:
        (x, y), path = curr_map.pop(0)

        if maze[x][y] == "P":
            return path

        if (x, y) in visited:
            continue
        visited.append((x, y))

        directions = get_all_dirs(x, y, hint_dirs)

        for direction in directions:
            nx, ny = cand_update((x, y), direction)

            if is_valid(nx, ny, maze) and (nx, ny) not in visited:
                curr_map.append(((nx, ny), path + [(nx, ny)]))

    return None

maze = [
    ["S", "T", "L", "X", "T"],
    ["X", "X", "T", "X", "L"],
    ["T", "L", "T", "T", "P"],
    ["L", "X", "L", "X", "X"],
    ["T", "T", "T", "L", "T"]
]

hints = {
    (0, 1): "right",
    (0, 2): "right",
    (0, 4): "down",
    (1, 2): "down",
    (1, 4): "left",
    (2, 0): "right",
    (2, 1): "down",
    (2, 2): "right",
    (2, 3): "right",
    (3, 0): "down",
    (3, 2): "right",
    (4, 0): "right",
    (4, 1): "right",
    (4, 2): "up",
    (4, 3): "right",
    (4, 4): "left",
}

mapa = find_path(maze, hints)

print("Шлях:")
print(mapa)
