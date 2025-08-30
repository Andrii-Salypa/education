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
#ДОПРАЦЮВАТИ, за прикладом працює, інакше луп
current_map = []
mapa = []

# 1. Find S
x, y = start_found(maze)

# 2. Choose where to go and go
candidates = {
        "up": (x - 1, y),
        "down": (x + 1, y),
        "left": (x, y - 1),
        "right": (x, y + 1),
    }

x_prev = None
y_prev = None
for candidate in candidates:
    x_temp, y_temp = candidates[candidate]
    if 0 <= x_temp < len(maze) and 0 <= y_temp < len(maze[0]) and maze[x_temp][y_temp] != "X":
        x_prev, y_prev = x, y
        x, y = x_temp, y_temp

mapa.append((x, y))
print((x, y))
# 3. Read a hint

is_wandering = True
while is_wandering:
    if maze[x][y] == "P":
        print("You`ve escaped")
        break
    candidates = {
            "up": (x - 1, y),
            "down": (x + 1, y),
            "left": (x, y - 1),
            "right": (x, y + 1),
        }

    x_temp, y_temp = cand_update((x, y), hints[(x, y)])
    not_prev = candidates[hints[(x, y)]] != (x_prev, y_prev)
    not_wall = maze[x_temp][y_temp] != "X"
    not_out_of_maze = 0 <= x_temp < len(maze) and 0 <= y_temp < len(maze[0])

    if not_prev and not_wall and not_out_of_maze:
 #в окрему змінну
        x_prev, y_prev = x, y
        x, y = candidates[hints[(x, y)]]
        print((x, y))
        mapa.append((x, y))
    else:
        for candidate in candidates:
            x_temp, y_temp = cand_update((x, y), candidate)
            if (0 <= x_temp < len(maze)
                    and 0 <= y_temp < len(maze[0])
                    and maze[x_temp][y_temp] != "X"
                    and candidates[hints[(x, y)]] != (x_prev, y_prev)):
                x_prev, y_prev = x, y
                x, y = x_temp, y_temp
                mapa.append((x, y))

print(mapa)


# 3.1. Check for previous step
# 3.2. Check for next step`s if it is a map`s edge
# 4. Go for a hint
# 5. Repeat previous steps
# 6. If hint fooled you, step back where you`ve been fooled
# 7.



start_found(maze)


