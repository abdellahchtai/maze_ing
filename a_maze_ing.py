#!/bin/env python3.10
from renderer import ft_render
from parsing import parse_config
import sys


if len(sys.argv) != 2:
    sys.exit(1)
config = parse_config(sys.argv[1])
if isinstance(config, str):
    print(config)
    sys.exit(1)
maze = ft_render(config)
file_name = config["OUTPUT_FILE"]
path = maze.path_finder()
with open(file_name, "w") as file:
    grid = maze.grid
    width = config["WIDTH"]
    height = config["HEIGHT"]
    assert isinstance(width, int)
    assert isinstance(height, int)
    for y in range(height):
        for x in range(width):
            north = grid[y][x].north
            east = grid[y][x].east
            south = grid[y][x].south
            west = grid[y][x].west
            value_dec = north * 1 + east * 2 + south * 4 + west * 8
            file.write(format(value_dec, 'X'))
        file.write("\n")
    # coordinates
    file.write("\n")
    entry = config["ENTRY"]
    assert isinstance(entry, tuple)
    x, y = entry
    file.write(f"{x},{y}")
    file.write("\n")
    exit_coord = config["EXIT"]
    assert isinstance(exit_coord, tuple)
    x, y = exit_coord
    file.write(f"{x},{y}")
    file.write("\n")
    # write the path
    if path:
        i = 0
        while i < len(path) - 1:
            x0, y0 = path[i]
            x1, y1 = path[i + 1]
            if y1 == y0 and x1 < x0:
                file.write("W")
            if y1 == y0 and x1 > x0:
                file.write("E")
            if y1 < y0 and x1 == x0:
                file.write("N")
            if y1 > y0 and x1 == x0:
                file.write("S")
            i += 1
